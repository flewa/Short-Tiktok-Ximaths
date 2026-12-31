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
// plans : liste de numéros à refaire, ou rien pour tout ; garde : conserve les images déjà calculées ; pct : taille du calcul 3D avant agrandissement
export async function images(dir, { cpu = os.cpus().length, pct = 72, plans, garde } = {}) {
  const py = await blender(), D = dir + "/sortie/relief", im = D + "/im"; if (!garde && !plans) fs.rmSync(im, { recursive: true, force: true });
  await Promise.all(Array.from({ length: cpu }, (_, i) => sh(process.execPath, [ICI + "/dessins.mjs", dir, String(i), String(cpu)])));
  const { plans: P, fin } = JSON.parse(fs.readFileSync(D + "/info.json")), film = (await import(path.resolve(dir, "film.js"))).default, J = [], D2 = [];
  film.plans.forEach((p, i) => { if (p.dessin || p.reprises || p.emprunte || (plans && !plans.includes(i))) return; const a = Math.ceil(P[i] * 30 - 1e-6), b = Math.ceil((P[i + 1] ?? fin) * 30 - 1e-6) - 1; if (plans && !garde) for (let f = a; f <= b; f++) fs.rmSync(`${im}/${f}.jpg`, { force: true }); const n = Math.max(plans && plans.length < cpu ? Math.ceil(cpu / plans.length) : 1, Math.round((b - a) / (p.demi ? 60 : 30))), pair = (v) => (p.demi ? v - ((v - a) % 2) : v); if (p.demi) D2.push([a, b]); for (let k = 0; k < n; k++) { const x = pair(a + Math.round(((b - a + 1) * k) / n)), y = (k === n - 1 ? b + 1 : pair(a + Math.round(((b - a + 1) * (k + 1)) / n))) - 1; J.push([(y - x) / (p.demi ? 2 : 1), () => sh(py, [ICI + "/relief.py", dir, `${x}-${y}${p.demi ? "/2" : ""}`, String(pct), "reprise"])]); } });
  await parLot(J.sort((x, y) => y[0] - x[0]).map((q) => q[1]), cpu);
  await parLot(D2.map(([a, b]) => () => devine(im, a, b)), cpu);
}
