// L'amorce donnée à whisper reste courte : avec le script entier, il saute le début.
// Cale le texte connu sur la voix, sans service extérieur : whisper.cpp (modèle base) puis alignement lettre à lettre.
import fs from "fs"; import os from "os"; import path from "path"; import { sh } from "./outils.mjs"; import { groupes, norme } from "./texte.mjs";
const WH = path.join(os.homedir(), ".cache/hyperframes/whisper"), BIN = WH + "/whisper.cpp/build/bin/whisper-cli", MOD = WH + "/models/ggml-base.bin", BIAIS = 0.07;
export const pret = () => fs.existsSync(BIN) && fs.existsSync(MOD);
export async function ecoute(dir, texte, fils = 2) { // -> [[lettre, instant]]
  const V = 3, cache = dir + "/lettres.json", cle = fs.statSync(dir + "/voix.mp3").size + ":" + V + ":" + texte; if (fs.existsSync(cache)) { const j = JSON.parse(fs.readFileSync(cache)); if (j.cle === cle) return j; }
  const tmp = fs.mkdtempSync(os.tmpdir() + "/voix-"); await sh("ffmpeg", ["-v", "error", "-y", "-i", dir + "/voix.mp3", "-ar", "16000", "-ac", "1", tmp + "/v.wav"]);
  await sh(BIN, ["-m", MOD, "-l", "fr", "-t", String(fils), "-bs", "1", "-bo", "1", "-f", tmp + "/v.wav", "-ojf", "-of", tmp + "/v", "-dtw", "base", "-nfa", "--prompt", "Léo, Mamie, Zoé."]);
  const d = JSON.parse(fs.readFileSync(tmp + "/v.json", "utf8")), L = []; let entendu = "";
  const mots = []; for (const s of d.transcription) { entendu += s.text; for (const t of s.tokens) { if (t.text.startsWith("[_") || t.t_dtw < 0) continue; const p = [t.text.trim(), Math.max(0, t.t_dtw / 100 - BIAIS)]; if (t.text.startsWith(" ") || !mots.length) mots.push([p]); else mots.at(-1).push(p); } }
  for (const m of mots) { const brut = m.map((q) => q[0]).join(""), x = norme(brut), lent = m.flatMap(([q, t]) => [...q.replace(/[^\p{L}\p{N}%€]/gu, "")].map(() => t)); [...x].forEach((q, i) => L.push([q, lent[Math.min(i, lent.length - 1)] ?? m[0][1]])); }
  const duree = +(await sh("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dir + "/voix.mp3"])); fs.rmSync(tmp, { recursive: true });
  const r = { cle, duree, entendu: entendu.trim(), lettres: L }; fs.writeFileSync(cache, JSON.stringify(r)); return r;
}
export function cale(film, { lettres: B, duree }) {
  const G = groupes(film), A = []; G.forEach((g, i) => { g.i0 = A.length; for (const w of g.dit.split(/\s+/)) for (const q of norme(w)) A.push(q); g.i1 = A.length - 1; });
  const n = A.length, m = B.length, D = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1)); // plus longue suite commune
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) D[i][j] = A[i] === B[j][0] ? D[i + 1][j + 1] + 1 : Math.max(D[i + 1][j], D[i][j + 1]);
  const T = new Array(n).fill(null); for (let i = 0, j = 0; i < n && j < m; ) if (A[i] === B[j][0] && D[i][j] === D[i + 1][j + 1] + 1) T[i++] = B[j++][1]; else if (D[i + 1][j] >= D[i][j + 1]) i++; else j++;
  const ok = T.filter((q) => q !== null).length / n; let a = -1; for (let i = 0; i <= n; i++) if (i === n || T[i] !== null) { const x = a < 0 ? 0 : T[a], y = i === n ? duree : T[i]; for (let k = a + 1; k < i; k++) T[k] = x + ((y - x) * (k - a)) / (i - a); a = i; }
  const deb = G.map((g, i) => (i ? T[g.i0] : 0)); for (let i = 1; i < deb.length; i++) deb[i] = Math.max(deb[i], deb[i - 1] + 0.18);
  const r3 = (x) => Math.round(x * 100) / 100, cues = {}, plans = [], caps = G.map((g, i) => { if (g.debut) plans[g.plan] = r3(i ? deb[i] - 0.05 : 0); if (g.repere) cues[g.repere] = r3(Math.max(0, deb[i] - 0.05)); return [r3(i ? deb[i] - 0.05 : 0), r3(Math.min((deb[i + 1] ?? 1e9) - 0.05, T[g.i1] + 0.95)), g.txt]; });
  const fin = Math.round((duree + (film.reste ?? 1.6)) * 30) / 30; for (let i = 0; i < film.plans.length; i++) plans[i] ??= fin; for (let i = 1; i < plans.length; i++) plans[i] = r3(Math.max(plans[i], plans[i - 1] + (film.plans[i - 1].min ?? 0.6))); return { caps, cues, plans, fin, reconnu: ok, voix: duree };
}
