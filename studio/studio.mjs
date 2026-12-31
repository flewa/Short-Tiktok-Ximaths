#!/usr/bin/env node
// Studio Ximaths. node studio/studio.mjs textes|scripts|voix|photos|produire|publications <film…>   (« tous » = tous les films)
import fs from "fs"; import os from "os"; import path from "path"; import { sh, parLot } from "./outils.mjs"; import { aDire, clarte, publications } from "./texte.mjs"; import { ecoute, cale, pret } from "./calage.mjs";
const ICI = import.meta.dirname, FILMS = path.join(ICI, "../films"), CPU = os.cpus().length, [cmd, ...args] = process.argv.slice(2), MUS = JSON.parse(fs.readFileSync(ICI + "/musiques/musiques.json"));
const noms = () => (args[0] === "tous" || !args.length ? fs.readdirSync(FILMS).filter((n) => fs.existsSync(`${FILMS}/${n}/film.js`)) : args.filter((n) => !n.includes("=") && !/^[\d.,]+$/.test(n))), D = (n) => `${FILMS}/${n}`, lit = async (n) => (await import(D(n) + "/film.js")).default;
const ecritPublications = (n, film) => { // un fichier par réseau : titre, ligne vide, texte à publier
  const s = D(n) + "/sortie", P = publications(film, MUS[film.musique]); fs.mkdirSync(s, { recursive: true }); fs.rmSync(s + "/publication.txt", { force: true });
  fs.writeFileSync(s + "/publication-tiktok.txt", P.tiktok.texte + "\n"); fs.writeFileSync(s + "/publication-youtube.txt", `${P.youtube.titre}\n\n${P.youtube.texte}\n`);
};
const LUFS = async (f) => { const s = await sh("ffmpeg", ["-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], { err: 1 }), q = s.slice(s.lastIndexOf("Summary")); return [+q.match(/I:\s+(-?[\d.]+)/)[1], +q.match(/Peak:\s+(-?[\d.]+)/)[1]]; };
async function prepare(n, fils) {
  const film = await lit(n); if (film.etat === "script") throw new Error(`${n} : script pas encore mis en scène`); const v = await ecoute(D(n), aDire(film).replace(/\[[^\]]*\]\s*/g, ""), fils), K = cale(film, v); fs.mkdirSync(D(n) + "/sortie", { recursive: true }); fs.writeFileSync(D(n) + "/sortie/cales.json", JSON.stringify(K));
  if (K.reconnu < 0.8) throw new Error(`${n} : voix et texte ne correspondent qu'à ${Math.round(K.reconnu * 100)} % ; entendu : ${v.entendu}`); return { film, K, c: clarte(film, K) };
}
async function son(n, film, K) { // voix au premier plan, musique bien présente qui s'efface sous les mots et remonte à la fin
  const voix = D(n) + "/voix.mp3", [iv] = await LUFS(voix), mus = `${ICI}/musiques/${film.musique}.mp3`, out = D(n) + "/sortie/son.wav", f1 = K.voix, sil = film.silence ? K.cues[film.silence] - 0.12 : -9; // `silence` : repère où la musique se tait un instant
  if (!MUS[film.musique]) throw new Error(`${n} : musique inconnue « ${film.musique} »`);
  await sh("ffmpeg", ["-v", "error", "-y", "-i", voix, "-ss", String(film.musiqueDepart ?? 0), "-i", mus, "-filter_complex", `[0:a]highpass=f=70,volume=${(-17 - iv).toFixed(1)}dB,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140,aformat=channel_layouts=stereo:sample_rates=48000,apad=whole_dur=${K.fin},asplit[v][cle];[1:a]aformat=channel_layouts=stereo:sample_rates=48000,atrim=0:${K.fin},volume='if(between(t,${sil},${sil + 2.5}),0,if(gt(t,${f1}),0.62,0.42))':eval=frame,afade=t=out:st=${K.fin - 0.25}:d=0.25[m];[m][cle]sidechaincompress=threshold=0.05:ratio=2.2:attack=25:release=260[md];[v][md]amix=2:normalize=0:duration=first[x]`, "-map", "[x]", "-t", String(K.fin), out]);
  const [i] = await LUFS(out), fin = D(n) + "/sortie/son.m4a"; await sh("ffmpeg", ["-v", "error", "-y", "-i", out, "-af", `volume=${(-13.6 - i).toFixed(2)}dB,alimiter=limit=0.8:attack=3:release=60:level=false`, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", fin]); fs.rmSync(out); return fin;
}
const rendu = (n, a, b, o) => sh(process.execPath, [ICI + "/rendu.mjs", D(n), String(a), String(b), o]);
if (cmd === "textes") { let bon = true; for (const n of noms()) { const f = await lit(n), c = clarte(f); console.log(`\n== ${n} (${c.mots} mots)${c.erreurs.map((e) => "\n  ERREUR " + e).join("")}${c.alertes.map((e) => "\n  attention " + e).join("")}\n${aDire(f)}`); bon &&= !c.erreurs.length; } process.exit(bon ? 0 : 1); }
else if (cmd === "scripts") { // document à relire avant production, tiré des films encore à l'état de script
  const net = (x) => x.replace(/@[\w-]+\s*/g, "").replace(/[|~]/g, " ").replace(/\*/g, "").replace(/\s+/g, " ").trim(), O = []; let k = 0;
  for (const n of noms()) { const f = await lit(n); if (f.etat !== "script") continue; const c = clarte(f); O.push(`## ${++k}. ${f.titre}`, `Exercice ${f.exercice} · environ ${Math.round(c.mots * 0.37 + 1.6)} s · musique : ${MUS[f.musique].titre}`, "| | Voix | Image |\n|---|---|---|\n" + f.plans.map((p, i) => `| ${i + 1} | ${net(p.dit)} | ${p.image} |`).join("\n"), `**Chiffres :** ${f.calcul}`, `**Description :** ${f.description} ${f.mots_cles}`); }
  fs.writeFileSync(FILMS + "/SCRIPTS.md", `# ${k} scripts à valider\n\n${O.join("\n\n")}\n`); console.log(`${k} scripts dans films/SCRIPTS.md`); }
else if (cmd === "publications") { for (const n of noms()) { ecritPublications(n, await lit(n)); console.log(n, "textes TikTok et YouTube écrits"); } }
else if (cmd === "voix") { await parLot(args.map((s) => async () => { const i = s.indexOf("="), n = s.slice(0, i); await sh("curl", ["-fsS", "-m", "90", "-o", D(n) + "/voix.mp3", s.slice(i + 1)]); console.log(n, "voix reçue"); }), 10); }
else if (cmd === "photos") { // écoute une voix à la fois (tous les cœurs), puis dessine en parallèle
  const L = noms(), P = []; for (const n of L) try { P.push({ n, ...(await prepare(n, CPU)) }); } catch (e) { console.error("ECHEC", e.message); process.exitCode = 1; }
  await parLot(P.map(({ n, K, c }) => async () => { const ts = args.find((q) => /^[\d.,]+$/.test(q)) || K.plans.flatMap((a, i) => { const b = K.plans[i + 1] ?? K.fin; return [a + 0.4, (a + b) / 2, b - 0.1]; }).map((q) => q.toFixed(2)).join(","); try { await rendu(n, ts, "photo", D(n) + "/sortie/photos.jpg"); console.log(n, JSON.stringify({ ...c, duree: K.fin, reconnu: +K.reconnu.toFixed(2), reperes: K.cues, plans: K.plans })); } catch (e) { console.error("ECHEC", n, e.message); process.exitCode = 1; } }), CPU); }
else if (cmd === "produire") {
  if (!pret()) throw new Error("outil de calage absent : lance une fois « npx hyperframes transcribe voix.mp3 --engine whisper --model base --language fr »");
  const t0 = Date.now(), L = noms(), tps = () => ((Date.now() - t0) / 1000).toFixed(1) + " s", force = args.includes("force=1"); let rate = 0;
  const Q = []; for (const n of L) try { const p = await prepare(n, CPU); p.c.alertes.forEach((e) => console.log(`${n} : attention, ${e}`)); if (p.c.erreurs.length && !force) throw new Error(`${n} : pas assez clair\n  ` + p.c.erreurs.join("\n  ")); Q.push({ n, ...p }); } catch (e) { rate++; console.error("ECHEC", e.message); }
  const P = (await parLot(Q.map((p) => async () => { try { return { ...p, audio: await son(p.n, p.film, p.K) }; } catch (e) { rate++; console.error("ECHEC", e.message); } }), CPU)).filter(Boolean); console.log("voix calées et son mixé :", tps());
  const J = []; for (const p of P) { const N = Math.round(p.K.fin * 30), k = Math.max(1, Math.min(CPU, Math.ceil(N / 230))); p.N = N; p.seg = []; for (let i = 0; i < k; i++) { const a = Math.round((N * i) / k), b = Math.round((N * (i + 1)) / k), o = `${D(p.n)}/sortie/seg${i}.mp4`; p.seg.push(o); J.push(async () => { try { await rendu(p.n, a, b, o); } catch (e) { p.ko = e.message; } }); } }
  await parLot(J, CPU); console.log("images dessinées :", tps());
  await parLot(P.map((p) => async () => { try {
    if (p.ko) throw new Error(p.ko); const s = D(p.n) + "/sortie", l = s + "/liste.txt", o = `${s}/${p.n}.mp4`; fs.writeFileSync(l, p.seg.map((q) => `file '${q}'`).join("\n"));
    await sh("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", l, "-i", p.audio, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", o]); [l, ...p.seg].forEach((q) => fs.rmSync(q));
    const [im, [i, pk]] = await Promise.all([sh("ffprobe", ["-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", o]), LUFS(o), sh("ffmpeg", ["-v", "error", "-y", "-i", o, "-vf", "fps=1,scale=216:-1,tile=10x4", "-frames:v", "1", s + "/planche.jpg"])]); if (parseInt(im) !== p.N) throw new Error(`${im} images au lieu de ${p.N}`);
    ecritPublications(p.n, p.film); console.log(`OK ${p.n} : ${p.K.fin.toFixed(1)} s, ${(fs.statSync(o).size / 1e6).toFixed(1)} Mo, ${i} LUFS, crête ${pk} dB, accroche ${(p.K.plans[1] ?? 0).toFixed(1)} s`);
  } catch (e) { rate++; console.error("ECHEC", p.n, e.message); } }), CPU); console.log(`${L.length - rate}/${L.length} vidéos en ${tps()}`); process.exit(rate ? 1 : 0);
} else console.log("commandes : textes | scripts | voix nom=url… | photos nom [instants] | produire noms… | publications noms… (ou tous)");
