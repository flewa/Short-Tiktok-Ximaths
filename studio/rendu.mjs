// Dessine les images [a, b[ d'un film et les encode : node rendu.mjs <dossier> <a> <b> <sortie.mp4>
import { createCanvas, loadImage, GlobalFonts } from "@napi-rs/canvas"; import { spawn } from "child_process"; import fs from "fs"; import path from "path"; import { once } from "events"; import { moteur } from "./moteur.js";
const ICI = import.meta.dirname, [dir, a, b, out] = process.argv.slice(2), film = (await import(path.resolve(dir, "film.js"))).default, cales = JSON.parse(fs.readFileSync(dir + "/sortie/cales.json"));
GlobalFonts.registerFromPath(ICI + "/polices/montserrat-800.ttf", "Montserrat"); const images = {}, noms = new Set([...film.plans.map((p) => p.decor), "pile"]);
for (const n of noms) images[n] = await loadImage(`${ICI}/decors/${n}.${n === "pile" ? "png" : "jpg"}`);
const canvas = createCanvas(1080, 1920), dessine = moteur({ canvas, nouveau: createCanvas, images, film, cales });
if (b === "photo") { const ts = a.split(",").map(Number), w = 270, h = 480, m = Math.min(ts.length, 9), P = createCanvas(m * w, Math.ceil(ts.length / m) * h), c = P.getContext("2d"); ts.forEach((t, i) => { dessine(t); c.drawImage(canvas, (i % m) * w, Math.floor(i / m) * h, w - 4, h - 4); }); fs.writeFileSync(out, P.toBuffer("image/jpeg", 88)); process.exit(0); }
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-threads", "1", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-video_track_timescale", "15360", out], { stdio: ["pipe", "inherit", "inherit"] }), fini = once(ff, "close");
for (let f = +a; f < +b; f++) { dessine(f / 30); if (!ff.stdin.write(Buffer.from(canvas.data()))) await once(ff.stdin, "drain"); }
ff.stdin.end(); process.exit((await fini)[0]);
