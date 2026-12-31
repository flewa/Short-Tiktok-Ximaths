// Style « cahier » : le même moteur, redessiné à la main. On habille le contexte de dessin : traits qui tremblent, aplats, encre sur papier quadrillé.
const INK = "#23233b", PAPIER = "#fbf7ea", PI = Math.PI;
const alea = (i, j, s) => { const q = Math.sin(i * 127.1 + j * 311.7 + s * 74.7) * 43758.5453; return (q - Math.floor(q)) * 2 - 1; };
const doux = (k) => k * k * (3 - 2 * k), bruit = (x, y, s) => { const i = Math.floor(x), j = Math.floor(y), a = doux(x - i), b = doux(y - j); return (alea(i, j, s) * (1 - a) + alea(i + 1, j, s) * a) * (1 - b) + (alea(i, j + 1, s) * (1 - a) + alea(i + 1, j + 1, s) * a) * b; };
const rvb = (s) => { let m; if (typeof s !== "string") return null; if ((m = s.match(/^#(.)(.)(.)$/))) return [1, 2, 3].map((i) => parseInt(m[i] + m[i], 16)); if (/^#.{6}$/.test(s)) return [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16)); if ((m = s.match(/^rgba?\(([^)]*)\)/))) return m[1].split(",").map(Number); return null; };
const lum = (c) => (c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11) / 255;
// couleurs de feutre : les fonds bleu nuit deviennent du papier, le reste est un peu passé
const fond = (s) => { const c = rvb(s); if (!c) return s; if (c[3] !== undefined && c[3] < 0.6) return "rgba(0,0,0,0)"; const [r, g, b] = c; if (b > r + 14 && lum(c) < 0.27) return "#fffdf5"; if (lum(c) > 0.93) return "#fffdf8"; const q = (v, p) => Math.round(v * 0.88 + p * 0.12); return `rgb(${q(r, 250)},${q(g, 244)},${q(b, 230)})`; };
const trait = (s) => { const c = rvb(s); if (!c) return s; if (c[3] !== undefined && c[3] < 0.6) return "rgba(0,0,0,0)"; return lum(c) > 0.8 ? INK : lum(c) < 0.16 ? INK : s; };
const encre = (s) => { const c = rvb(s); if (!c) return s; const [r, g, b] = c; if (Math.max(r, g, b) - Math.min(r, g, b) < 60) return INK; if (r > 200 && g > 150) return "#d9480f"; if (lum(c) > 0.5) return `rgb(${Math.round(r * 0.6)},${Math.round(g * 0.6)},${Math.round(b * 0.6)})`; return s; };
export const temps = { t: 0 };
class Main {
  constructor(r) { this.r = r; this.ouvert = false; this.x = this.y = 0; this._f = this._s = "#000"; }
  get g() { return Math.floor(temps.t * 6) % 3; } // le dessin « respire » : trois versions du trait, six fois par seconde
  d(x, y) { const a = 3.1, s = this.g; return [x + bruit(x / 46, y / 46, s) * a + bruit(x / 15, y / 15, s + 5) * 0.8, y + bruit(x / 46 + 40, y / 46, s) * a + bruit(x / 15, y / 15 + 40, s + 5) * 0.8]; }
  beginPath() { this.ouvert = false; this.r.beginPath(); } closePath() { this.r.closePath(); }
  moveTo(x, y) { this.r.moveTo(...this.d(x, y)); this.x = x; this.y = y; this.ouvert = true; }
  lineTo(x, y) { if (!this.ouvert) return this.moveTo(x, y); const n = Math.max(1, Math.min(40, Math.ceil(Math.hypot(x - this.x, y - this.y) / 26))), a = this.x, b = this.y; for (let i = 1; i <= n; i++) this.r.lineTo(...this.d(a + ((x - a) * i) / n, b + ((y - b) * i) / n)); this.x = x; this.y = y; }
  courbe(f, n) { for (let i = 1; i <= n; i++) this.r.lineTo(...this.d(...f(i / n))); [this.x, this.y] = f(1); }
  quadraticCurveTo(p, q, x, y) { if (!this.ouvert) this.moveTo(p, q); const a = this.x, b = this.y; this.courbe((k) => { const m = 1 - k; return [m * m * a + 2 * m * k * p + k * k * x, m * m * b + 2 * m * k * q + k * k * y]; }, 10); }
  bezierCurveTo(p, q, u, v, x, y) { if (!this.ouvert) this.moveTo(p, q); const a = this.x, b = this.y; this.courbe((k) => { const m = 1 - k; return [m ** 3 * a + 3 * m * m * k * p + 3 * m * k * k * u + k ** 3 * x, m ** 3 * b + 3 * m * m * k * q + 3 * m * k * k * v + k ** 3 * y]; }, 14); }
  ellipse(x, y, a, b, rot, s, e, ccw) { let D = e - s; const T = 2 * PI; if (!ccw) D = D >= T ? T : ((D % T) + T) % T; else D = -D >= T ? -T : -(((-D % T) + T) % T); const C = Math.cos(rot), S = Math.sin(rot), P = (k) => { const w = s + D * k, u = Math.cos(w) * a, v = Math.sin(w) * b; return [x + u * C - v * S, y + u * S + v * C]; }; if (Math.max(a, b) < 9) { this.r.ellipse(x, y, a, b, rot, s, e, !!ccw); return; } const p = P(0); if (this.ouvert) this.lineTo(...p); else this.moveTo(...p); this.courbe(P, Math.max(8, Math.min(48, Math.ceil((Math.abs(D) * Math.max(a, b)) / 11)))); }
  arc(x, y, r, s, e, ccw) { this.ellipse(x, y, r, r, 0, s, e, ccw); }
  rect(x, y, w, h) { this.ouvert = false; this.moveTo(x, y); this.lineTo(x + w, y); this.lineTo(x + w, y + h); this.lineTo(x, y + h); this.lineTo(x, y); this.r.closePath(); this.ouvert = false; }
  roundRect(x, y, w, h, q = 0) { q = Math.min(Array.isArray(q) ? q[0] : q, w / 2, h / 2, 22); this.ouvert = false; this.moveTo(x + q, y); this.lineTo(x + w - q, y); this.quadraticCurveTo(x + w, y, x + w, y + q); this.lineTo(x + w, y + h - q); this.quadraticCurveTo(x + w, y + h, x + w - q, y + h); this.lineTo(x + q, y + h); this.quadraticCurveTo(x, y + h, x, y + h - q); this.lineTo(x, y + q); this.quadraticCurveTo(x, y, x + q, y); this.r.closePath(); this.ouvert = false; }
  createLinearGradient() { const L = []; return { addColorStop: (k, c) => L.push([k, c]), get plat() { return L.slice().sort((a, b) => Math.abs(a[0] - 0.4) - Math.abs(b[0] - 0.4))[0][1]; } }; } createRadialGradient() { return this.createLinearGradient(); }
  set fillStyle(v) { this._f = v?.plat ?? v; } get fillStyle() { return this._f; } set strokeStyle(v) { this._s = v?.plat ?? v; } get strokeStyle() { return this._s; }
  fill(...a) { this.r.fillStyle = fond(this._f); this.r.fill(...a); }
  stroke() { this.r.strokeStyle = trait(this._s); const w = this.r.lineWidth; this.r.lineWidth = w * 0.86; this.r.stroke(); this.r.lineWidth = w; }
  fillRect(x, y, w, h) { if (this.r.globalCompositeOperation === "source-atop" || w >= 1000) return; this.beginPath(); this.rect(x, y, w, h); this.fill(); }
  strokeText(s, x, y) { const w = this.r.lineWidth; this.r.lineWidth = w * 1.5; this.r.strokeStyle = PAPIER; this.r.strokeText(s, x, y); this.r.lineWidth = w; }
  fillText(s, x, y) { const e = encre(this._f), w = this.r.lineWidth; this.r.fillStyle = this.r.strokeStyle = e; this.r.fillText(s, x, y); this.r.lineJoin = "round"; this.r.lineWidth = parseFloat(this.r.font.match(/([\d.]+)px/)?.[1] ?? 40) * 0.045; this.r.strokeText(s, x, y); this.r.lineWidth = w; } // feutre : la même lettre repassée
  set font(v) { this.r.font = v.replace(/^800 /, "400 ").replace(/([\d.]+)px/, (_, n) => `${n * 1.16}px`); } get font() { return this.r.font; }
  drawImage(im, ...a) { this.r.drawImage(im.vrai ?? im, ...a); }
}
for (const k of ["save", "restore", "translate", "rotate", "scale", "transform", "setTransform", "getTransform", "clearRect", "measureText", "clip", "setLineDash"]) Main.prototype[k] = function (...a) { return this.r[k](...a); };
for (const k of ["lineWidth", "lineCap", "lineJoin", "globalAlpha", "globalCompositeOperation", "textAlign", "textBaseline", "imageSmoothingQuality", "lineDashOffset", "miterLimit"]) Object.defineProperty(Main.prototype, k, { get() { return this.r[k]; }, set(v) { this.r[k] = v; } });
export const habille = (canvas) => { const m = new Main(canvas.getContext("2d")); return { vrai: canvas, width: canvas.width, height: canvas.height, getContext: () => m }; };
// Décors : la page d'un cahier et quelques traits, dessinés avec la même main
export function decor(nom, nouveau) {
  const C = nouveau(1104, 1962), r = C.getContext("2d"), m = habille(C).getContext(); r.fillStyle = PAPIER; r.fillRect(0, 0, 1104, 1962);
  r.lineWidth = 1.6; for (let y = 24, i = 0; y < 1962; y += 24, i++) { r.strokeStyle = i % 4 ? "rgba(120,150,215,0.20)" : "rgba(110,100,190,0.42)"; r.beginPath(); r.moveTo(0, y); r.lineTo(1104, y); r.stroke(); } r.strokeStyle = "rgba(110,100,190,0.30)"; for (let x = 96; x < 1104; x += 96) { r.beginPath(); r.moveTo(x, 0); r.lineTo(x, 1962); r.stroke(); }
  m.lineCap = m.lineJoin = "round"; const L = (p, w = 6, col = INK, f) => { m.beginPath(); p.forEach((q, i) => (i ? m.lineTo(...q) : m.moveTo(...q))); if (f) { m.closePath(); m.fillStyle = f; m.fill(); } m.strokeStyle = col; m.lineWidth = w; m.stroke(); };
  const sol = (y) => { L([[0, y], [1104, y + 6]], 7); for (let i = 0; i < 26; i++) L([[i * 46 - 10, y + 44], [i * 46 + 20, y + 12]], 3, "#9a98ad"); };
  if (nom === "classe") { L([[110, 330], [1000, 330], [1000, 905], [110, 905]], 9, INK, "#6f9f84"); L([[110, 330], [1000, 330], [1000, 905], [110, 905], [110, 330]], 9); L([[90, 925], [1020, 925]], 9); sol(1600); }
  else if (nom === "rue") { let x = -30; for (const [w, h, f] of [[210, 560, "#f0b9a0"], [170, 430, "#f6dc9a"], [260, 620, "#b9d3e8"], [190, 470, "#f0b9a0"], [180, 580, "#cfe0b8"], [200, 440, "#f6dc9a"]]) { const b = 1560; L([[x, b], [x, b - h], [x + w / 2, b - h - 120], [x + w, b - h], [x + w, b]], 6, INK, f); for (let i = 0; i < 2; i++) for (let j = 0; j < 3; j++) L([[x + 34 + i * (w - 118), b - h + 40 + j * 130], [x + 84 + i * (w - 118), b - h + 40 + j * 130], [x + 84 + i * (w - 118), b - h + 104 + j * 130], [x + 34 + i * (w - 118), b - h + 104 + j * 130]], 4, INK, "#fffdf8"); x += w; } sol(1560); }
  else if (nom === "cuisine") { L([[690, 1540], [690, 900], [1010, 900], [1010, 1540]], 7, INK, "#cfe0ea"); L([[690, 1130], [1010, 1130]], 6); L([[724, 980], [724, 1070]], 9); L([[724, 1170], [724, 1290]], 9); L([[70, 1540], [70, 1180], [560, 1180], [560, 1540]], 7, INK, "#f2d3a4"); L([[50, 1180], [580, 1180]], 12); L([[315, 1190], [315, 1540]], 5); sol(1545); }
  else if (nom === "soir") { m.beginPath(); m.arc(930, 165, 84, 0, 7); m.fillStyle = "#f6dc7a"; m.fill(); m.strokeStyle = INK; m.lineWidth = 6; m.stroke(); for (const [x, y] of [[150, 240], [330, 420], [640, 250], [980, 560], [120, 640]]) for (let a = 0; a < 3; a++) L([[x - 22 * Math.cos(a * 1.05), y - 22 * Math.sin(a * 1.05)], [x + 22 * Math.cos(a * 1.05), y + 22 * Math.sin(a * 1.05)]], 5, "#d9920f"); sol(1640); }
  else sol(1640);
  return C;
}
