# Rendu « cinéma », étape « optique » : images/s doublées ou quadruplées par un réseau d'images intermédiaires (RIFE), puis tout ce que fait une vraie caméra :
# lueurs (bloom), traînées anamorphiques, reflets et poussières d'objectif, air chaud, aberration chromatique, distorsion, vignettage, étalonnage, netteté, grain.
# python optique.py <dossier du film> [plans, ex. 0,3]      lit sortie/relief/im/<image à 30/s>.png, écrit sortie/relief/im60/<image à 60/s>.jpg
import sys, os, json, math, re
os.environ.setdefault("OMP_NUM_THREADS", "1"); import numpy as np, cv2; from multiprocessing import Pool; cv2.setNumThreads(1)
ICI = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1920; RIFE = os.environ.get("RIFE"); _s = None; _f = {}
def lit(p):
    if p not in _f:
        if len(_f) > 3: _f.pop(next(iter(_f)))
        _f[p] = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    return _f[p]
def entre(a, b, k): # image à la fraction k entre a et b
    global _s
    if k <= .01: return a
    if k >= .99: return b
    if np.abs(a - b).mean() < .0012: return a * (1 - k) + b * k
    if _s is None: import onnxruntime as o; q = o.SessionOptions(); q.intra_op_num_threads = 1; _s = o.InferenceSession(RIFE, q, providers=["CPUExecutionProvider"])
    h, w = a.shape[:2]; ph, pw = -h % 64, -w % 64; g = lambda x: np.pad(x, ((0, ph), (0, pw), (0, 0)), mode="edge").transpose(2, 0, 1)[None]
    n = [i.name for i in _s.get_inputs()]; r = _s.run(None, {n[0]: g(a), n[1]: g(b), n[2]: np.full((1, 1, 1, 1), k, np.float32)})[0]; return np.clip(r[0].transpose(1, 2, 0)[:h, :w], 0, 1)
def _fixe(): # cartes calculées une fois : distorsion, aberration, vignettage, poussières
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (x - W / 2) / (H / 2), (y - H / 2) / (H / 2); r2 = u * u + v * v; M = []
    for c in (-1, 0, 1): k = (1 + .018 * (r2 - .9) + c * .0011 * r2) * .985; M.append((u * k * H / 2 + W / 2, v * k * H / 2 + H / 2))
    vig = 1 - .34 * np.clip((r2 - .32) / 1.0, 0, 1) ** 1.3; g = np.random.default_rng(7); s = np.zeros((H // 4, W // 4), np.float32)
    for _ in range(150): cv2.circle(s, (int(g.integers(0, W // 4)), int(g.integers(0, H // 4))), int(g.integers(1, 13)), float(g.uniform(.1, .7)), -1, cv2.LINE_AA)
    for _ in range(26): p = g.uniform(0, 1, 4) * (W // 4, H // 4, 60, 30); cv2.line(s, (int(p[0]), int(p[1])), (int(p[0] + p[2] - 30), int(p[1] + p[3] - 15)), .4, 1, cv2.LINE_AA)
    return M, vig[..., None], cv2.GaussianBlur(s, (0, 0), 1.6)[..., None], [g.normal(0, 1, (H // 2 + 64, W // 2 + 64, 1)).astype(np.float32) for _ in range(3)], (x, y)
_c = None
def objectif(a, g, o): # a : image RVB 0-1 ; g : numéro à 60/s ; o : réglages du plan
    global _c; _c = _c or _fixe(); M, vig, sale, G, (x, y) = _c; t = g / 60; a = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC); a = np.clip(a, 0, 1)
    flou = cv2.GaussianBlur(a, (0, 0), 1.3); a = np.clip(a + .55 * (a - flou), 0, 1)                                                  # netteté
    ch = o.get("chaud", 0)
    if ch: p = cv2.resize(a, (W // 8, H // 8), interpolation=cv2.INTER_AREA); m = np.clip((p[..., 0] - .8) * 4, 0, 1) * np.clip((p[..., 0] - p[..., 2]) * 3, 0, 1); m = cv2.GaussianBlur(np.roll(m, -14, 0), (0, 0), 12); m = cv2.resize(np.clip(m * 7, 0, 1), (W, H)) * ch * 3; dx = m * np.sin(y / 17 + t * 19 + np.sin(x / 31 + t * 7)); a = cv2.remap(a, x + dx, y + .5 * dx, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) # air chaud
    l = a * a; p = cv2.resize(l, (W // 4, H // 4), interpolation=cv2.INTER_AREA); hl = np.clip(p - o.get("seuil", .6), 0, 1) * 1.6; B = .5 * cv2.GaussianBlur(hl, (0, 0), 4) + .5 * cv2.GaussianBlur(hl, (0, 0), 13) + .55 * cv2.GaussianBlur(hl, (0, 0), 38)
    vf = np.clip(p.min(2, keepdims=True) * .3 + p.max(2, keepdims=True) * .7 - .84, 0, 1) * 6; an = cv2.GaussianBlur(vf, (0, 0), sigmaX=46, sigmaY=.9); an = an[..., None] if an.ndim == 2 else an; an = an * np.float32((.35, .62, 1.)) * o.get("trait", .5)      # traînée bleue horizontale
    fa = sum(cv2.warpAffine(cv2.GaussianBlur(hl, (0, 0), 5 + 4 * k), np.float32([[-z, 0, W / 8 * (1 + z)], [0, -z, H / 8 * (1 + z)]]), (W // 4, H // 4)) * np.float32(q) for k, (z, q) in enumerate(((.55, (.5, .9, 1.)), (.9, (1., .6, .4)), (.3, (.6, 1., .6))))) * o.get("reflet", .1)
    e = (B * o.get("lueur", .55) + an + fa) * (1 + 1.5 * sale); e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LINEAR); l = 1 - (1 - np.clip(l, 0, 1)) * (1 - np.clip(e, 0, .97)); a = np.sqrt(l)
    a = np.dstack([cv2.remap(a[..., c], *M[c], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for c in range(3)]) * vig                           # distorsion, franges, vignettage
    lu = a.mean(2, keepdims=True); a = lu + (a - lu) * o.get("sat", 1.14); a = a + .1 * (a - .5) * 4 * a * (1 - a); a = a + (1 - lu) ** 2 * np.float32((-.012, .0, .018)) + lu ** 2 * np.float32((.016, .004, -.016)); a = a * o.get("expo", 1.) # contraste, ombres froides, lumières chaudes
    s = (g * 37 % 64, g * 23 % 64); gr = G[g % 3][s[0]:s[0] + H // 2, s[1]:s[1] + W // 2]; gr = cv2.resize(gr, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]; a = a + gr * .016 * (1 - .6 * lu); return np.clip(a, 0, 1)
def tache(q):
    im, out, g, f0, f1, k, o = q; a = lit(f"{im}/{f0}.png"); a = a if f0 == f1 else entre(a, lit(f"{im}/{f1}.png"), k); cv2.imwrite(f"{out}/{g}.jpg", cv2.cvtColor((objectif(a, g, o) * 255 + .5).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 93])
def travail(d, plans=None, seulement=None):
    R = d + "/sortie/relief"; I = json.load(open(R + "/info.json")); C = json.load(open(R + "/cine.json")); P = I["plans"] + [I["fin"]]; im = f"{R}/{os.environ.get('IM', 'im')}"; out = f"{R}/{os.environ.get('IM60', 'im60')}"; os.makedirs(out, exist_ok=True); faits = sorted(int(n[:-4]) for n in os.listdir(im) if re.fullmatch(r"\d+\.png", n)); T = []
    for i in range(len(P) - 1):
        if plans and i not in plans: continue
        a, b = math.ceil(P[i] * 30 - 1e-6), math.ceil(P[i + 1] * 30 - 1e-6) - 1; F = [f for f in faits if a <= f <= b]
        if not F: continue
        cp = [c for c in C["coupes"] if a < c <= b]
        for g in range(math.ceil(P[i] * 60 - 1e-6), math.ceil(P[i + 1] * 60 - 1e-6)):
            x = g / 2; ca = [c for c in cp if g >= 2 * c]; cb = [c for c in cp if g < 2 * c]; L = [f for f in F if f >= (ca[-1] if ca else a) and f < (cb[0] if cb else b + 1)] or F; f0 = max([f for f in L if f <= x], default=L[0]); f1 = min([f for f in L if f >= x], default=L[-1]); f0 = min(f0, f1); k = 0 if f0 == f1 else (x - f0) / (f1 - f0)
            if not seulement or g in seulement: T.append((im, out, g, f0, f1, k, C["optique"].get(str(i), {})))
    return T
if __name__ == "__main__":
    import time; t0 = time.time(); T = travail(sys.argv[1], [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 and sys.argv[2] else None, [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None); n = int(os.environ.get("FILS", os.cpu_count()))
    with Pool(n) as p:
        for _ in p.imap_unordered(tache, T, chunksize=12 if len(T) > 60 else 1): pass
    print("optique", len(T), "images", round(time.time() - t0, 1), "s")
