// Style « relief » : enchaîne dessins.mjs puis Blender (relief.py), un plan par processus, autant de processus que de cœurs.
import fs from "fs"; import os from "os"; import path from "path"; import { sh, parLot } from "../outils.mjs";
const ICI = import.meta.dirname, VENV = process.env.BLENDER_ENV || path.join(os.homedir(), ".cache/ximaths-blender"), PY = VENV + "/bin/python";
export async function blender() { if (fs.existsSync(PY)) return PY; console.log("installation de Blender (430 Mo, une seule fois)…"); await sh("python3", ["-m", "venv", VENV]); await sh(PY, ["-m", "pip", "install", "-q", "bpy==5.3.1"]); return PY; }
// plans : liste de numéros à refaire, ou rien pour tout ; garde : conserve les images déjà calculées ; pct : taille du calcul 3D avant agrandissement
export async function images(dir, { cpu = os.cpus().length, pct = 72, plans, garde } = {}) {
  const py = await blender(), D = dir + "/sortie/relief", im = D + "/im"; if (!garde && !plans) fs.rmSync(im, { recursive: true, force: true });
  await Promise.all(Array.from({ length: cpu }, (_, i) => sh(process.execPath, [ICI + "/dessins.mjs", dir, String(i), String(cpu)])));
  const { plans: P, fin } = JSON.parse(fs.readFileSync(D + "/info.json")), film = (await import(path.resolve(dir, "film.js"))).default, J = [];
  film.plans.forEach((p, i) => { if (p.dessin || p.reprises || (plans && !plans.includes(i))) return; const a = Math.ceil(P[i] * 30 - 1e-6), b = Math.ceil((P[i + 1] ?? fin) * 30 - 1e-6) - 1; if (plans && !garde) for (let f = a; f <= b; f++) fs.rmSync(`${im}/${f}.jpg`, { force: true }); J.push([b - a, () => sh(py, [ICI + "/relief.py", dir, `${a}-${b}`, String(pct), "reprise"])]); });
  await parLot(J.sort((x, y) => y[0] - x[0]).map((q) => q[1]), cpu);
}
