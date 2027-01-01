// Style « relief » : enchaîne dessins.mjs puis Blender (relief.py), un plan par processus, autant de processus que de cœurs.
import fs from "fs"; import os from "os"; import path from "path"; import { sh, parLot } from "../outils.mjs";
const ICI = import.meta.dirname, VENV = process.env.BLENDER_ENV || path.join(os.homedir(), ".cache/ximaths-blender"), PY = VENV + "/bin/python";
export async function blender() { if (fs.existsSync(PY)) return PY; console.log("installation de Blender (430 Mo, une seule fois)…"); await sh("python3", ["-m", "venv", VENV]); await sh(PY, ["-m", "pip", "install", "-q", "bpy==5.3.1"]); return PY; }
// Plans `demi` : une image sur deux est calculée, l'autre est devinée à partir de ses voisines (10 fois moins de travail). Plans calmes seulement : ce qui vole ou marche vite bave.
async function devine(im, a, b) {
  const t = `${im}/demi${a}`; fs.rmSync(t, { recursive: true, force: true }); fs.mkdirSync(t, { recursive: true }); let n = 0; for (let f = a; f <= b; f += 2) fs.copyFileSync(`${im}/${f}.jpg`, `${t}/p${String(n++).padStart(4, "0")}.jpg`);
  await sh("ffmpeg", ["-v", "error", "-y", "-threads", "1", "-framerate", "15", "-i", t + "/p%04d.jpg", "-vf", "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=fdiff:scd_threshold=8", "-q:v", "2", "-start_number", "0", t + "/o%04d.jpg"]);
  for (let f = a + 1; f <= b; f += 2) { const o = `${t}/o${String(f - a).padStart(4, "0")}.jpg`; fs.copyFileSync(fs.existsSync(o) ? o : `${im}/${f - 1}.jpg`, `${im}/${f}.jpg`); } fs.rmSync(t, { recursive: true });
}
// ---------- rendu « cinéma » (`rendu: "cine"` dans film.js) : cine.py calcule 15 images/s (30 si le plan a `pas: 1`), optique.py invente les autres jusqu'à 60/s et ajoute les effets d'objectif ----------
const OPT = process.env.OPTIQUE_ENV || path.join(os.homedir(), ".cache/ximaths-optique"), RIFE = OPT + "/rife_v425lite.onnx";
async function outilsOptique() { if (!fs.existsSync(OPT + "/bin/python")) { await sh("python3", ["-m", "venv", OPT]); await sh(OPT + "/bin/python", ["-m", "pip", "install", "-q", "onnxruntime==1.32.0", "opencv-python-headless", "numpy"]); } if (!fs.existsSync(RIFE)) { await sh("curl", ["-fsSL", "-m", "120", "-o", RIFE + ".tmp", "https://huggingface.co/t9749/rife-4.25-lite-onnx/resolve/main/rife_v425lite.onnx"]); fs.renameSync(RIFE + ".tmp", RIFE); } }
async function cine(dir, { cpu, pct, plans, garde, py }) {
  const D = dir + "/sortie/relief", im = D + "/im", { plans: P, fin, cues: K } = JSON.parse(fs.readFileSync(D + "/info.json")), film = (await import(path.resolve(dir, "film.js"))).default, J = [], t0 = Date.now(); await outilsOptique();
  const coupes = (film.coupes ?? []).map(([q, d = 0]) => Math.ceil((K[q] + d) * 30 - 1e-6)); fs.writeFileSync(D + "/cine.json", JSON.stringify({ coupes, optique: Object.fromEntries(film.plans.map((p, i) => [i, p.optique ?? {}])) }));
  film.plans.forEach((p, i) => { if (p.dessin || p.emprunte || (plans && !plans.includes(i))) return; const a = Math.ceil(P[i] * 30 - 1e-6), b = Math.ceil((P[i + 1] ?? fin) * 30 - 1e-6) - 1, F = new Set([b]); for (let f = a; f <= b; f += p.pas ?? 2) F.add(f); for (const c of coupes) if (c > a && c <= b) { F.add(c - 1); F.add(c); } const L = [...F].sort((x, y) => x - y); if (plans && !garde) L.forEach((f) => fs.rmSync(`${im}/${f}.png`, { force: true }));
    const n = Math.max(1, Math.round(L.length / 20)); for (let k = 0; k < n; k++) { const l = L.slice(Math.round((L.length * k) / n), Math.round((L.length * (k + 1)) / n)); J.push([l.length, () => sh(py, [ICI + "/cine.py", dir, l.join(","), String(pct), "reprise"])]); } });
  await parLot(J.sort((x, y) => y[0] - x[0]).map((q) => q[1]), cpu); console.log("3D :", Math.round((Date.now() - t0) / 1000), "s"); process.env.RIFE = RIFE; await sh(OPT + "/bin/python", [ICI + "/optique.py", dir, plans ? plans.join(",") : ""]); console.log("60 images/s et objectif :", Math.round((Date.now() - t0) / 1000), "s");
}
// plans : liste de numéros à refaire, ou rien pour tout ; garde : conserve les images déjà calculées ; pct : taille du calcul 3D avant agrandissement
export async function images(dir, { cpu = os.cpus().length, pct = 72, plans, garde } = {}) {
  const py = await blender(), D = dir + "/sortie/relief", im = D + "/im"; if (!garde && !plans) fs.rmSync(im, { recursive: true, force: true });
  await Promise.all(Array.from({ length: cpu }, (_, i) => sh(process.execPath, [ICI + "/dessins.mjs", dir, String(i), String(cpu)])));
  if ((await import(path.resolve(dir, "film.js"))).default.rendu === "cine") return cine(dir, { cpu, pct: pct === 72 ? 50 : pct, plans, garde, py });
  const { plans: P, fin } = JSON.parse(fs.readFileSync(D + "/info.json")), film = (await import(path.resolve(dir, "film.js"))).default, J = [], D2 = [];
  film.plans.forEach((p, i) => { if (p.dessin || p.reprises || p.emprunte || (plans && !plans.includes(i))) return; const a = Math.ceil(P[i] * 30 - 1e-6), b = Math.ceil((P[i + 1] ?? fin) * 30 - 1e-6) - 1; if (plans && !garde) for (let f = a; f <= b; f++) fs.rmSync(`${im}/${f}.jpg`, { force: true }); const n = Math.max(plans && plans.length < cpu ? Math.ceil(cpu / plans.length) : 1, Math.round((b - a) / (p.demi ? 60 : 30))), pair = (v) => (p.demi ? v - ((v - a) % 2) : v); if (p.demi) D2.push([a, b]); for (let k = 0; k < n; k++) { const x = pair(a + Math.round(((b - a + 1) * k) / n)), y = (k === n - 1 ? b + 1 : pair(a + Math.round(((b - a + 1) * (k + 1)) / n))) - 1; J.push([(y - x) / (p.demi ? 2 : 1), () => sh(py, [ICI + "/relief.py", dir, `${x}-${y}${p.demi ? "/2" : ""}`, String(pct), "reprise"])]); } });
  await parLot(J.sort((x, y) => y[0] - x[0]).map((q) => q[1]), cpu);
  await parLot(D2.map(([a, b]) => () => devine(im, a, b)), cpu);
}
