/* Moteur commun à toutes les vidéos : personnages, décors, affichages, sous-titres.
   moteur(...) renvoie dessine(t) : l'image est une fonction pure du temps t (secondes). */
import { accessoires } from "./accessoires.js";
export function moteur({ canvas, nouveau, images, film, cales }) {
  const main = canvas.getContext("2d");
  let c = main; // contexte courant (écran, calque teinté ou vignette de foule)
  const W = 1080, H = 1920, PI = Math.PI, INK = "#15120f", SKIN = "#ffffff", RED = "#f4592f";
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const seg = (t, a, b) => cl((t - a) / (b - a));
  const lerp = (a, b, k) => a + (b - a) * k;
  const io = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const out = (k) => 1 - Math.pow(1 - k, 4);
  const back = (k) => (k <= 0 ? 0 : 1 + 2.4 * Math.pow(k - 1, 3) + 1.4 * Math.pow(k - 1, 2));
  const spring = (t, f = 2.2, d = 5) => (t <= 0 ? 0 : 1 - Math.exp(-d * t) * Math.cos(2 * PI * f * t));
  const kick = (t, a = 0.13) => (t <= 0 ? 0 : a * Math.exp(-6 * t) * Math.sin(t * 21));
  const hash = (n) => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
  let T = 0;
  const line = (col, w) => { c.strokeStyle = col; c.lineWidth = w; c.stroke(); };
  const poly = (p, close) => { c.beginPath(); p.forEach((q, i) => (i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); if (close) c.closePath(); };
  const mix = (h, k) => { // k > 0 éclaircit, k < 0 assombrit vers un violet froid
    const n = parseInt(h.slice(1), 16), a = [n >> 16, (n >> 8) & 255, n & 255], b = k > 0 ? [255, 246, 226] : [22, 16, 48];
    return "rgb(" + a.map((v, i) => Math.round(lerp(v, b[i], Math.abs(k)))).join(",") + ")";
  };

  // ---------- les personnages ----------
  const SHIRT = [["#dfe6ee", "plain"], ["#c8d3bd", "plain"], ["#2f7fd6", "run"], ["#e9d5c0", "plain"], ["#b9c4d6", "plain"], ["#e4dcea", "plain"], ["#d8e3e0", "plain"], ["#efe2c4", "plain"], ["#d9d3cc", "plain"], ["#cfdbe8", "plain"]];
  const LOOK = [
    { hair: "bun", hc: "#a4a8b8", gl: 1 }, { hair: "bald", hc: "#a9a7a5", mo: "#a9a7a5" }, { hair: "tuft", hc: "#5a2f1a" }, { hair: "curly", hc: "#e9b13c" }, { hair: "beanie", hc: "#2c3350", mo: "#3a2618" },
    { hair: "long", hc: "#a63c1e" }, { hair: "bob", hc: "#1f1b22" }, { hair: "bald", hc: "#6b4a30", mo: "#d9822b" }, { hair: "curly", hc: "#4a2c1c", gl: 1 }, { hair: "long", hc: "#e8c15a" },
  ];
  function pear(x, top, bot, w, sh, flare) {
    c.moveTo(x - sh, top);
    if (flare) { c.lineTo(x - w, bot - 12); c.quadraticCurveTo(x, bot + 14, x + w, bot - 12); c.lineTo(x + sh, top); }
    else { c.bezierCurveTo(x - sh - 14, top + (bot - top) * 0.35, x - w, bot - 96, x - w, bot - 44); c.bezierCurveTo(x - w, bot + 4, x - w * 0.5, bot, x, bot); c.bezierCurveTo(x + w * 0.5, bot, x + w, bot + 4, x + w, bot - 44); c.bezierCurveTo(x + w, bot - 96, x + sh + 14, top + (bot - top) * 0.35, x + sh, top); }
    c.quadraticCurveTo(x, top - 12, x - sh, top); c.closePath();
  }
  function cloth(x, top, bot, w, st, k, flare, lw) {
    const sh = 36 * Math.min(1.25, Math.max(0.8, k)), g = c.createLinearGradient(x - w, top, x + w, bot), path = () => { c.beginPath(); pear(x, top, bot, w, sh, flare); };
    g.addColorStop(0, mix(st.f, 0.16)); g.addColorStop(0.45, st.f); g.addColorStop(1, mix(st.f, -0.42));
    path(); c.fillStyle = g; c.fill(); c.save(); path(); c.clip();
    const d = mix(st.f, -0.34), l = mix(st.f, 0.5); c.globalAlpha *= 0.85; c.fillStyle = d;
    if (st.pat === "stripe") for (let y = top + 34 * k; y < bot; y += 34 * k) c.fillRect(x - w, y, w * 2, 11 * k);
    if (st.pat === "run") { c.fillStyle = "#fff"; c.fillRect(x - w, bot - 30, w * 2, 9); c.fillStyle = "#1d2748"; c.fillRect(x - w, bot - 21, w * 2, 40); }
    if (st.pat === "sailor") { c.fillStyle = "#33518a"; for (let y = top + 26; y < bot; y += 25) c.fillRect(x - w, y, w * 2, 9); }
    if (st.pat === "dot") { c.fillStyle = l; for (let y = top + 24 * k, r = 0; y < bot; y += 27 * k, r++) for (let q = -4; q <= 4; q++) { c.beginPath(); c.arc(x + (q + (r % 2) / 2) * 30 * k, y, 5.5 * k, 0, 7); c.fill(); } }
    if (st.pat === "check") { for (let y = top + 24 * k; y < bot; y += 36 * k) c.fillRect(x - w, y, w * 2, 7 * k); for (let q = -4; q <= 4; q++) c.fillRect(x + q * 32 * k + 12 * k, top - 10, 7 * k, bot - top + 20); }
    if (st.pat !== "sailor" && st.pat !== "plain" && st.pat !== "run") {
      c.fillStyle = mix(st.f, -0.5); c.fillRect(x - w, bot - 62 * k, w * 2, 15 * k); // ceinture et boucle
      c.beginPath(); c.moveTo(x + 5, top); c.lineTo(x + 7, bot); line(mix(st.f, -0.55), 3.4);
      c.fillStyle = "#e8b84a"; c.fillRect(x - 11 * k, bot - 66 * k, 26 * k, 23 * k); c.fillStyle = mix(st.f, -0.5); c.fillRect(x - 5 * k, bot - 60 * k, 14 * k, 11 * k);
      for (let y = top + 34 * k; y < bot - 74 * k; y += 28 * k) { c.beginPath(); c.arc(x + 18 * k, y, 5 * k, 0, 7); c.fillStyle = "#ffe9b0"; c.fill(); line(INK, 1.6); }
      poly([[x - 26 * k, top - 8], [x + 2, top + 30 * k], [x + 30 * k, top - 8]], true); c.fillStyle = l; c.fill(); line(INK, 3);
    }
    c.restore(); c.save(); path(); c.clip(); // liseré de lumière à gauche
    c.translate(lw * 0.95, 0); path(); line("rgba(255,244,220,0.55)", 4); c.restore();
    path(); line(INK, lw);
  }

  // ---------- le stickman ----------
  const HR = 64, HY = -292;
  function rig(p) { const { lean = 0, aL = [0.35, 0.2], aR = [0.35, 0.2] } = p;
    const n = [lean * 90, -226], sh = (sd) => [n[0] + sd * 30, -196];
    const arm = (a, sd) => { const s = sh(sd), e = [s[0] + sd * Math.sin(a[0]) * 56, s[1] + Math.cos(a[0]) * 56]; return [s, e, [e[0] + sd * Math.sin(a[1]) * 56, e[1] + Math.cos(a[1]) * 56]]; };
    return { n, L: arm(aL, -1), R: arm(aR, 1), hd: [lean * 130, HY] };
  }
  const feet = (p) => [-1, 1].map((sd) => { const w = p.walk || 0, ph = w ? Math.sin(w + (sd > 0 ? PI : 0)) : 0; return [sd * (p.st || 27) + ph * 30, w ? -Math.max(0, Math.cos(w + (sd > 0 ? PI : 0))) * 24 : 0]; });
  function shadow(p, r) { // ombre portée au sol, projetée vers la droite
    const { x, y, s = 1, hop = 0, sun = [0.62, 0.17, 0.34] } = p; if (!sun) return;
    c.save(); c.translate(x + hop * sun[0] * 0.6, y - 2); c.transform(s, 0, -sun[0] * s, -sun[1] * s, 0, 0);
    c.beginPath(); for (const f of feet(p)) { c.rect(f[0] - 9, -100, 18, 104); } pear(r.n[0], -232, -88, 80, 36, false); c.moveTo(r.hd[0] + HR, HY); c.arc(r.hd[0], HY, HR, 0, 7);
    c.fillStyle = `rgba(14,8,34,${sun[2]})`; c.fill("nonzero"); c.restore();
  }
  function man(p) {
    const { x, y, s = 1, lean = 0, sq = 1, hop = 0, eyes = "dot", mouth = "smile", look = [0, 0], tilt = 0, coatOf = null, open = 0, seed = 1, who = 0 } = p;
    const r = rig(p), lw = 7.6 * Math.pow(s, -0.25); shadow(p, r);
    c.save(); c.lineCap = c.lineJoin = "round"; c.translate(x, y - hop); c.scale(s / Math.sqrt(sq), s * sq);
    const br = 1 + Math.sin(T * 2.6 + seed * 1.9) * 0.008; c.scale(1, br); // respiration
    if (p.bird) { bird(p, r, lw); c.restore(); return; }
    for (const [i, f] of feet(p).entries()) { // jambes et bottines
      const sd = i ? 1 : -1; c.beginPath(); c.moveTo(r.n[0] * 0.25 + sd * 20, -98); c.quadraticCurveTo(sd * 30, -54, f[0], f[1] - 16); line(INK, 10);
      c.beginPath(); c.moveTo(f[0] - 11, f[1] - 30); c.lineTo(f[0] + 11, f[1] - 30); c.lineTo(f[0] + 11, f[1] - 14); c.quadraticCurveTo(f[0] + 34, f[1] - 13, f[0] + 32, f[1]); c.lineTo(f[0] - 12, f[1]); c.closePath(); c.fillStyle = "#4b3226"; c.fill(); line(INK, 5.5);
    }
    if (LOOK[who].hair === "long") { c.save(); c.translate(...r.hd); c.rotate(tilt + lean * 0.25); longHair(LOOK[who].hc, lw); c.restore(); }
    const top = -236, sc = 1, st = p.habit || null;
    if (!st || sc < 1 || open > 0) cloth(r.n[0], top, -86, 76, { f: SHIRT[who][0], pat: SHIRT[who][1] }, 1, false, lw);
    if (st) {
      const bot = Math.min(-8, top + st.len * (sc < 1 ? sc * 0.86 : sc * 1.08)), w = st.w * (sc < 1 ? Math.max(0.93, sc) : sc) + (sc < 1 ? 6 : 4);
      if (open < 0.02) cloth(r.n[0], top, bot, w, st, cl(sc, 0.72, 1.3), !!st.robe, lw);
      else for (const [sd, a] of [[-1, r.L], [1, r.R]]) { // pans du manteau tenus ouverts
        const h = a[2], o = open, x0 = r.n[0] + sd * lerp(4, 30, o);
        c.beginPath(); c.moveTo(r.n[0] + sd * 10, top - 4); c.lineTo(r.n[0] + sd * 38, top); c.quadraticCurveTo(lerp(r.n[0] + sd * w, h[0], o), lerp(top + 60, h[1] - 34, o), lerp(r.n[0] + sd * w, h[0] + sd * 10, o), lerp(bot - 40, h[1] + 8, o)); c.quadraticCurveTo(lerp(r.n[0] + sd * w, h[0] + sd * 6, o), bot - 10, lerp(r.n[0] + sd * w * 0.8, h[0] - sd * 16, o), bot + 8); c.lineTo(x0, bot); c.closePath();
        const g = c.createLinearGradient(r.n[0], 0, h[0], 0); g.addColorStop(0, "#8f2412"); g.addColorStop(1, RED); c.fillStyle = g; c.fill(); line(INK, lw);
      }
    }
    if (p.bib) dossard(r.n[0]);
    c.save(); c.translate(...r.hd); c.rotate(tilt + lean * 0.25); head(p, lw); c.restore();
    for (const [a, sd] of [[r.L, -1], [r.R, 1]]) { // bras fins et mitaines, devant le corps
      c.beginPath(); c.moveTo(...a[0]); c.quadraticCurveTo(a[1][0] * 1.04, a[1][1], a[2][0], a[2][1]); line(INK, 10);
      c.beginPath(); c.arc(a[2][0], a[2][1], 13.5, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 6);
      c.beginPath(); c.arc(a[2][0] - sd * 11, a[2][1] - 8, 6, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 4.5);
    }
    c.restore();
  }
  function longHair(col, lw) {
    c.beginPath(); c.moveTo(-HR - 4, -20); let y = -10; for (let i = 0; i < 5; i++) { c.lineTo(-HR - (i % 2 ? 6 : 22), y + 12); y += 24; } c.lineTo(-40, y - 6); c.lineTo(40, y - 6);
    for (let i = 4; i >= 0; i--) { c.lineTo(HR + (i % 2 ? 6 : 22), y - 12); y -= 24; } c.lineTo(HR + 4, -20); c.closePath(); c.fillStyle = mix(col, -0.2); c.fill(); line(INK, lw);
  }
  function head(p, lw) {
    const { eyes = "dot", mouth = "smile", look = [0, 0], seed = 1, who = 0, hat = 0 } = p, L = LOOK[who];
    const g = c.createRadialGradient(-18, -20, 10, 0, 0, HR * 1.12); g.addColorStop(0, SKIN); g.addColorStop(0.62, "#fbf8ff"); g.addColorStop(1, "#c3bbe0");
    c.beginPath(); c.arc(0, 0, HR, 0, 7); c.fillStyle = g; c.fill(); line(INK, lw * 1.12);
    const R = HR + 3, cap = (low, col) => { c.beginPath(); c.arc(0, 0, R, PI + low, -low); c.quadraticCurveTo(10, -HR * 0.95, -8, -HR * 0.62); c.quadraticCurveTo(-34, -HR * 0.4, -R * Math.cos(low), -R * Math.sin(low)); c.closePath(); c.fillStyle = col; c.fill(); line(INK, lw * 0.95); };
    const shine = () => { c.beginPath(); c.arc(-4, 2, HR - 6, PI * 1.2, PI * 1.42); line("rgba(255,255,255,0.45)", 5); };
    if (L.hair === "tuft") { c.beginPath(); c.moveTo(-34, -56); c.quadraticCurveTo(-44, -88, -20, -92); c.quadraticCurveTo(-24, -80, -12, -76); c.quadraticCurveTo(-8, -104, 18, -104); c.quadraticCurveTo(8, -90, 18, -78); c.quadraticCurveTo(28, -92, 46, -86); c.quadraticCurveTo(34, -76, 38, -53); c.quadraticCurveTo(4, -40, -34, -56); c.closePath(); c.fillStyle = L.hc; c.fill(); line(INK, lw * 0.95); }
    if (L.hair === "bun") { c.beginPath(); c.arc(0, -82, 21, 0, 7); c.fillStyle = L.hc; c.fill(); line(INK, lw * 0.95); cap(0.35, L.hc); shine(); }
    if (L.hair === "bob" || L.hair === "long") { cap(0.08, L.hc); shine(); }
    if (L.hair === "bob") for (const sd of [-1, 1]) { c.beginPath(); c.ellipse(sd * (HR + 1), 14, 15, 40, sd * -0.12, 0, 7); c.fillStyle = L.hc; c.fill(); line(INK, lw * 0.95); }
    if (L.hair === "bald") for (const sd of [-1, 1]) { c.beginPath(); for (let i = 0; i <= 9; i++) { const a = (i / 9) * 2 * PI, q = i % 2 ? 1 : 0.78; c.lineTo(sd * (HR - 3) + Math.cos(a) * 15 * q, 4 + Math.sin(a) * 25 * q); } c.closePath(); c.fillStyle = L.hc; c.fill(); line(INK, lw * 0.8); }
    if (L.hair === "curly") { for (const pass of [0, 1]) for (let i = 0; i < 8; i++) { const a = PI * 1.03 + (i / 7) * PI * 0.94; c.beginPath(); c.arc(Math.cos(a) * (HR - 2), Math.sin(a) * (HR - 2), pass ? 17 : 17 + lw * 0.9, 0, 7); c.fillStyle = pass ? L.hc : INK; c.fill(); } }
    if (L.hair === "beanie") { c.beginPath(); c.moveTo(-R, -18); c.bezierCurveTo(-R, -108, R, -108, R, -18); c.closePath(); c.fillStyle = L.hc; c.fill(); line(INK, lw); c.beginPath(); c.moveTo(-R - 3, -22); c.quadraticCurveTo(0, -46, R + 3, -22); line(INK, 25); c.beginPath(); c.moveTo(-R - 3, -22); c.quadraticCurveTo(0, -46, R + 3, -22); line(mix(L.hc, 0.22), 13); }
    if (hat) { poly([[-30, -54], [6, -138], [34, -52]], true); const h = c.createLinearGradient(-30, 0, 34, 0); h.addColorStop(0, "#ffd25a"); h.addColorStop(1, "#d9731f"); c.fillStyle = h; c.fill(); line(INK, lw * 0.9); c.beginPath(); c.arc(6, -140, 11, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, lw * 0.7); }
    face(eyes, mouth, look, seed, L);
  }
  function face(eyes, mouth, look, seed, L, glow) {
    const lx = look[0] * 13, ly = look[1] * 9, blink = (T + seed * 0.73) % 2.9 < 0.1;
    for (const sd of [-1, 1]) {
      const ex = sd * 21 + lx, ey = -2 + ly; c.beginPath();
      if (blink || eyes === "shut") { if (glow) continue; c.moveTo(ex - 11, ey); c.lineTo(ex + 11, ey); line(INK, 5); }
      else if (eyes === "happy") { c.arc(ex, ey + 5, 12, PI * 1.08, PI * 1.92); line(INK, 5.5); }
      else if (eyes === "wide") { const q = glow ? 19 : 16.5; c.arc(ex, ey, q, 0, 7); c.fillStyle = "#fff"; c.fill(); if (!glow) line(INK, 4.6); c.beginPath(); c.arc(ex + look[0] * 6.5, ey + look[1] * 6.5, glow ? 6.5 : 5, 0, 7); c.fillStyle = INK; c.fill(); }
      else { c.ellipse(ex, ey + 2, 8, 10, 0, 0, 7); c.fillStyle = INK; c.fill(); c.beginPath(); c.moveTo(ex - 14, ey - 7); c.lineTo(ex + 14, ey - 7); line(INK, 5); }
      if (glow) continue;
      const worry = mouth === "wavy" || mouth === "jaw", up = eyes === "wide" ? 27 : eyes === "happy" ? 20 : 19; // sourcils
      c.beginPath(); c.moveTo(ex - 12, ey - up - (worry ? sd * 6 : 0)); c.quadraticCurveTo(ex, ey - up - 6, ex + 12, ey - up + (worry ? sd * 6 : 0)); line(L && L.hc && L.hair !== "beanie" ? mix(L.hc, -0.25) : INK, 5.5);
    }
    if (glow) return;
    const mx = lx * 0.85, my = 28 + ly * 0.75;
    if (L && L.gl) { for (const sd of [-1, 1]) { c.beginPath(); c.arc(sd * 22 + lx, -2 + ly, 22, 0, 7); line("#3b2a22", 4); } c.beginPath(); c.moveTo(lx - 2, -4 + ly); c.lineTo(lx + 2, -4 + ly); line("#3b2a22", 4); }
    c.beginPath();
    if (mouth === "smile") { c.arc(mx, my - 9, 15, 0.35, PI - 0.35); line(INK, 5); }
    else if (mouth === "flat") { c.moveTo(mx - 12, my); c.lineTo(mx + 12, my); line(INK, 5); }
    else if (mouth === "wavy") { c.moveTo(mx - 18, my + 3); c.quadraticCurveTo(mx - 9, my - 8, mx, my + 1); c.quadraticCurveTo(mx + 9, my + 10, mx + 18, my - 1); line(INK, 5); }
    else if (mouth === "o") { c.ellipse(mx, my + 2, 9, 11, 0, 0, 7); c.fillStyle = "#3a0f12"; c.fill(); line(INK, 4); }
    else if (mouth === "grin" || mouth === "jaw") {
      const jaw = mouth === "jaw"; if (jaw) c.ellipse(mx, my + 7, 15, 21, 0, 0, 7); else { c.moveTo(mx - 24, my - 9); c.quadraticCurveTo(mx, my - 3, mx + 24, my - 9); c.quadraticCurveTo(mx + 19, my + 19, mx, my + 19); c.quadraticCurveTo(mx - 19, my + 19, mx - 24, my - 9); c.closePath(); }
      c.fillStyle = "#4a1015"; c.fill(); c.save(); c.clip(); c.beginPath(); c.ellipse(mx, my + (jaw ? 26 : 18), 13, 9, 0, 0, 7); c.fillStyle = "#e8556a"; c.fill(); if (!jaw) { c.fillStyle = "#fff"; c.fillRect(mx - 22, my - 12, 44, 9); } c.restore();
      c.beginPath(); if (jaw) c.ellipse(mx, my + 7, 15, 21, 0, 0, 7); else { c.moveTo(mx - 24, my - 9); c.quadraticCurveTo(mx, my - 3, mx + 24, my - 9); c.quadraticCurveTo(mx + 19, my + 19, mx, my + 19); c.quadraticCurveTo(mx - 19, my + 19, mx - 24, my - 9); c.closePath(); } line(INK, 4.5);
    }
    if (L && L.mo) { const m = my - 11; c.beginPath(); c.moveTo(mx, m - 5); c.bezierCurveTo(mx + 14, m - 13, mx + 26, m, mx + 38, m - 3); c.bezierCurveTo(mx + 32, m + 13, mx + 12, m + 12, mx, m + 4); c.bezierCurveTo(mx - 12, m + 12, mx - 32, m + 13, mx - 38, m - 3); c.bezierCurveTo(mx - 26, m, mx - 14, m - 13, mx, m - 5); c.closePath(); c.fillStyle = L.mo; c.fill(); line(INK, 4); }
  }
  const eyesOnly = (x, y, s, look, eyes, seed) => { c.save(); c.translate(x, y); c.scale(s, s); face(eyes, "", look, seed, null, true); c.restore(); };
  const sweat = (x, y, t) => { for (let i = 0; i < 3; i++) { const u = (t * 1.2 + i * 0.37) % 1; c.save(); c.globalAlpha = 1 - u; c.translate(x + (i - 1) * 34, y + u * 80 - Math.sin(u * PI) * 40); c.beginPath(); c.moveTo(0, -15); c.quadraticCurveTo(12, 4, 0, 10); c.quadraticCurveTo(-12, 4, 0, -15); c.fillStyle = "#9fdcff"; c.fill(); line(INK, 4); c.restore(); } };

  // ---------- calque teinté : fond les personnages dans la lumière du décor ----------
  const layer = nouveau(W, H); const lc = layer.getContext("2d");
  function tinted(col, a, fn) {
    const m = main.getTransform(); lc.setTransform(1, 0, 0, 1, 0, 0); lc.globalCompositeOperation = "source-over"; lc.globalAlpha = 1; lc.clearRect(0, 0, W, H); lc.setTransform(m);
    c = lc; fn(); c = main; lc.setTransform(1, 0, 0, 1, 0, 0); lc.globalCompositeOperation = "source-atop"; lc.globalAlpha = a; lc.fillStyle = col; lc.fillRect(0, 0, W, H);
    c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(layer, 0, 0); c.restore();
  }
  function txt(s, x, y, size, col, halo = 0.22) { c.font = `800 ${size}px Montserrat`; c.textAlign = "center"; c.textBaseline = "middle"; c.lineJoin = "round"; if (halo) { c.strokeStyle = INK; c.lineWidth = size * halo; c.strokeText(s, x, y + 2); } c.fillStyle = col; c.fillText(s, x, y); }
  function cross(x, y, k, col, w) { if (k <= 0) return; c.lineCap = "round"; for (const [cc, ww] of [[INK, w * 1.9], [col, w]]) { poly([[x - 26 * k, y - 26 * k], [x + 26 * k, y + 26 * k]]); line(cc, ww); poly([[x + 26 * k, y - 26 * k], [x - 26 * k, y + 26 * k]]); line(cc, ww); } }
  const confetti = (n, t, y0, y1) => { const cs = ["#ffd25a", "#ff6b4a", "#4fb3e8", "#8fd16a", "#fff"]; for (let i = 0; i < n; i++) { const u = (hash(i) + t * (0.12 + hash(i + 3) * 0.12)) % 1; c.save(); c.translate(hash(i + 7) * W + Math.sin(t * 2 + i) * 24, lerp(y0, y1, u)); c.rotate(t * 3 + i); c.fillStyle = cs[i % 5]; c.fillRect(-8, -4 * Math.abs(Math.sin(t * 5 + i)) - 1, 16, 8 * Math.abs(Math.sin(t * 5 + i)) + 2); c.restore(); } };

  const YE = "#ffd23d", OR = "#ff8a1f";
  function bird(p, r, lw) { // costume de poulet, dessiné dans le repère du personnage
    const { lean = 0, tilt = 0, eyes = "dot", mouth = "smile", look = [0, 0], seed = 1, who = 0 } = p, x = r.n[0];
    for (const [i, f] of feet(p).entries()) { const sd = i ? 1 : -1; c.beginPath(); c.moveTo(x * 0.25 + sd * 22, -80); c.lineTo(f[0], f[1] - 8); line(INK, 17); line(OR, 8); for (const q of [-1, 0, 1]) { c.beginPath(); c.moveTo(f[0], f[1] - 10); c.lineTo(f[0] + q * 24 + 5, f[1]); line(INK, 16); } for (const q of [-1, 0, 1]) { c.beginPath(); c.moveTo(f[0], f[1] - 10); c.lineTo(f[0] + q * 24 + 5, f[1]); line(OR, 7); } }
    for (const q of [-0.5, 0, 0.5]) { c.save(); c.translate(x - 78, -112); c.rotate(-1.1 + q); c.beginPath(); c.ellipse(0, -34, 17, 42, 0, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, lw * 0.9); c.restore(); } // queue
    const g = c.createLinearGradient(x - 90, -240, x + 90, -60); g.addColorStop(0, "#fff0a8"); g.addColorStop(0.45, YE); g.addColorStop(1, "#d98a1c");
    c.beginPath(); pear(x, -232, -62, 100, 44, false); c.fillStyle = g; c.fill(); c.save(); c.clip();
    c.beginPath(); c.ellipse(x, -112, 56, 62, 0, 0, 7); c.fillStyle = "#fff6d2"; c.fill(); for (let j = 0; j < 3; j++) for (let i = -1; i <= 1; i++) { c.beginPath(); c.arc(x + i * 30 + (j % 2) * 15 - 7, -148 + j * 27, 12, 0.3, PI - 0.3); line("#dfa63a", 4.5); } c.restore();
    c.beginPath(); pear(x, -232, -62, 100, 44, false); line(INK, lw);
    c.save(); c.translate(...r.hd); c.rotate(tilt + lean * 0.25);
    c.beginPath(); for (const [cx, cy, q] of [[-24, -84, 17], [2, -96, 21], [28, -84, 17]]) { c.moveTo(cx + q, cy); c.arc(cx, cy, q, 0, 7); } line(INK, lw * 2); c.fillStyle = "#ee3b2f"; c.fill(); // crête
    const h = c.createRadialGradient(-22, -30, 10, 0, 0, 96); h.addColorStop(0, "#fff0a8"); h.addColorStop(0.55, YE); h.addColorStop(1, "#dd8f1e"); c.beginPath(); c.arc(0, 0, HR + 17, 0, 7); c.fillStyle = h; c.fill(); line(INK, lw * 1.12);
    c.beginPath(); c.ellipse(0, 8, HR - 5, HR - 9, 0, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, lw * 0.8);
    c.save(); c.translate(0, 8); c.scale(0.95, 0.95); face(eyes, mouth, look, seed, { ...LOOK[who], hair: "none" }); c.restore();
    poly([[-25, -56], [25, -56], [2, -24]], true); c.fillStyle = OR; c.fill(); line(INK, lw * 0.85); c.beginPath(); c.moveTo(-18, -50); c.quadraticCurveTo(0, -44, 18, -50); line("#ffd08a", 4); c.restore();
    for (const [a, sd] of [[r.L, -1], [r.R, 1]]) { // ailes
      const [s, , h2] = a, dx = h2[0] - s[0], dy = h2[1] - s[1], n = Math.hypot(dx, dy) || 1, ux = dx / n, uy = dy / n, nx = -uy * sd, ny = ux * sd, P = (u, v) => [s[0] + sd * 8 + ux * u + nx * v, s[1] + uy * u + ny * v];
      c.beginPath(); c.moveTo(...P(-14, -18)); c.quadraticCurveTo(...P(70, -34), ...P(128, 4)); c.quadraticCurveTo(...P(112, 22), ...P(98, 16)); c.quadraticCurveTo(...P(88, 40), ...P(70, 30)); c.quadraticCurveTo(...P(56, 52), ...P(38, 38)); c.quadraticCurveTo(...P(8, 50), ...P(-14, 20)); c.closePath(); c.fillStyle = g; c.fill(); line(INK, lw * 0.95);
    }
  }
  function dossard(x) { c.save(); c.translate(x, -150); c.rotate(-0.03); c.beginPath(); c.roundRect(-37, -25, 74, 50, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 5); c.font = "800 32px Montserrat"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = INK; c.fillText("219", 0, 3); c.restore(); }
  function chien(x, y, s, w) { // chien au galop, vu de côté
    c.save(); c.translate(x, y); c.save(); c.scale(s, s * 0.16); c.beginPath(); c.arc(20, 0, 150, 0, 7); c.fillStyle = "rgba(14,8,34,0.32)"; c.fill(); c.restore();
    c.translate(0, -Math.abs(Math.sin(w)) * 34 * s); c.scale(s, s); c.rotate(Math.sin(w * 2) * 0.05); c.lineCap = c.lineJoin = "round"; const B = "#c97f3c", D = "#7a4420";
    for (const [px, ph, far] of [[-70, 0.5, 1], [72, 2.6, 1], [-84, 0, 0], [58, 2.1, 0]]) { const a = Math.sin(w + ph) * 0.9; c.beginPath(); c.moveTo(px, -80); c.quadraticCurveTo(px + Math.sin(a) * 50, -46, px + Math.sin(a) * 78, -12); line(INK, 35); line(far ? "#9a5c28" : B, 20); }
    c.beginPath(); c.moveTo(-108, -120); c.quadraticCurveTo(-170, -150, -160 + Math.sin(w * 2) * 14, -196); line(INK, 32); line(B, 17);
    const g = c.createLinearGradient(0, -170, 0, -50); g.addColorStop(0, "#eeb06a"); g.addColorStop(0.5, B); g.addColorStop(1, "#8d5122"); c.beginPath(); c.ellipse(0, -108, 122, 52, -0.06, 0, 7); c.fillStyle = g; c.fill(); line(INK, 8);
    c.beginPath(); c.moveTo(82, -128); c.lineTo(112, -160); line(INK, 62); line("#e4472e", 46);
    c.beginPath(); c.ellipse(178, -170, 46, 27, 0.12, 0, 7); c.fillStyle = "#f7dcb4"; c.fill(); line(INK, 8); c.beginPath(); c.moveTo(150, -152); c.quadraticCurveTo(160, -96 + Math.sin(w * 2) * 10, 180, -148); c.closePath(); c.fillStyle = "#f0647a"; c.fill(); line(INK, 6);
    c.beginPath(); c.arc(126, -196, 55, 0, 7); c.fillStyle = g; c.fill(); line(INK, 8); c.beginPath(); c.ellipse(186, -180, 38, 22, 0.1, 0, 7); c.fillStyle = "#f7dcb4"; c.fill(); c.beginPath(); c.ellipse(219, -190, 13, 11, 0, 0, 7); c.fillStyle = INK; c.fill();
    c.beginPath(); c.arc(148, -212, 16, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 5); c.beginPath(); c.arc(154, -210, 6, 0, 7); c.fillStyle = INK; c.fill();
    c.save(); c.translate(98, -232); c.rotate(0.6 + Math.sin(w * 2) * 0.3); c.beginPath(); c.ellipse(-12, 34, 21, 47, 0.2, 0, 7); c.fillStyle = D; c.fill(); line(INK, 8); c.restore(); c.restore();
  }
  const plumes = (n, u, x, y) => { for (let i = 0; i < n; i++) { const a = hash(i) * 6.3, d = 520 * out(cl(u / 0.9)) * (0.35 + hash(i + 4)), px = x + Math.cos(a) * d + Math.sin(u * 4 + i) * 26, py = y + Math.sin(a) * d * 0.8 + u * u * 170, al = 1 - seg(u, 0.9, 1.7); if (al <= 0) continue; c.save(); c.globalAlpha = al; c.translate(px, py); c.rotate(i + u * 3 * (hash(i + 2) - 0.5) * 3); c.beginPath(); c.moveTo(-30, 0); c.quadraticCurveTo(0, -22, 32, 0); c.quadraticCurveTo(0, 20, -30, 0); c.closePath(); c.fillStyle = i % 3 ? YE : "#fff"; c.fill(); line(INK, 5); c.beginPath(); c.moveTo(-40, 0); c.lineTo(20, 0); line(INK, 3.5); c.restore(); } };
  const pouf = (u, x, y, z = 1) => { if (u < 0 || u > 0.42) return; for (let i = 0; i < 13; i++) { const a = (i / 13) * 6.3, k = out(u / 0.42), q = 105 * z * (1 - k) * (0.7 + hash(i) * 0.6); if (q < 3) continue; c.beginPath(); c.arc(x + Math.cos(a) * 270 * z * k, y + Math.sin(a) * 300 * z * k, q, 0, 7); c.fillStyle = "#fffaf0"; c.fill(); line(INK, 7); } };

  function carton(x, y, k, haut, val, col = "#fff", w = 470) { // chronomètre
    if (k <= 0) return; c.save(); c.translate(x, y); c.scale(k, k); c.beginPath(); c.roundRect(-w / 2, -118, w, 236, 40); c.fillStyle = "rgba(10,6,24,0.35)"; c.save(); c.translate(0, 14); c.fill(); c.restore();
    const g = c.createLinearGradient(0, -118, 0, 118); g.addColorStop(0, "#2d3563"); g.addColorStop(1, "#141a3a"); c.fillStyle = g; c.fill(); line(INK, 20); line("#ffc93d", 8);
    txt(haut, 0, -66, 48, "#fff", 0); c.font = "800 138px Montserrat"; txt(val, 0, 34, 138 * Math.min(1, (w - 70) / c.measureText(val).width), col, 0.14); c.restore();
  }

  // ---------- décors : teinte de lumière et taille des personnages ----------
  const DECORS = {
    arrivee: {}, parcours: { sol: 1700 }, carte: { sol: 1862, taille: 0.55 }, stade: { teinte: ["#6f7dff", 0.09] }, classe: { sol: 1640, teinte: ["#ffb45a", 0.08] }, soir: { teinte: ["#ff9a5a", 0.12] },
    cuisine: { sol: 1580, teinte: ["#ff9a4a", 0.07] }, vestiaire: { teinte: ["#ff9a4a", 0.09] }, vestiaire_noir: { teinte: ["#14225c", 0.7] }, place: { teinte: ["#7f8fff", 0.1] }, plateau: { teinte: ["#ff7a4a", 0.08] }, musee: {}, rue: { sol: 1610, teinte: ["#ff9a6a", 0.08] },
  };
  // ---------- distribution : mêmes personnages d'une vidéo à l'autre ----------
  const robe = (f, pat) => ({ f, pat, len: 180, w: 88, robe: 1 }), manteau = (f, pat) => ({ f, pat, len: 164, w: 82 });
  const CAST = {
    leo: { who: 2, seed: 3 }, mamie: { who: 0, seed: 1, habit: robe("#8a4fa8", "dot"), k: 0.93 }, papi: { who: 1, seed: 2, habit: manteau("#2f8a5b", "check") }, zoe: { who: 3, seed: 4, habit: robe("#f2b632", "dot"), k: 0.84 },
    max: { who: 4, seed: 5, habit: manteau("#e4572e", "button"), k: 1.1 }, lila: { who: 5, seed: 6, habit: robe("#2a9d9a", "check") }, nina: { who: 6, seed: 7, habit: manteau("#e58aa8", "stripe"), k: 0.92 }, marcel: { who: 7, seed: 8, habit: manteau("#3f7fc4", "stripe") }, prof: { who: 8, seed: 9, habit: manteau("#3a3f5c", "button") }, rose: { who: 9, seed: 10, habit: robe("#8c3a34", "stripe") },
  };
  const HUMEUR = { content: ["happy", "grin"], sourit: ["dot", "smile"], neutre: ["dot", "flat"], malin: ["dot", "grin"], inquiet: ["wide", "wavy"], panique: ["wide", "jaw"], surpris: ["wide", "o"], dort: ["shut", "smile"], epuise: ["shut", "wavy"] };
  const GESTE = {
    repos: (t) => ({ aL: [0.6, 0.6 + Math.sin(t * 3) * 0.06], aR: [0.6, 0.6 - Math.sin(t * 3) * 0.06] }), montre: (t) => ({ aL: [0.7, 0.9], aR: [2.1, 2.65 + Math.sin(t * 8) * 0.13], tilt: -0.04 }), "montre-g": (t) => ({ aR: [0.7, 0.9], aL: [2.1, 2.65 + Math.sin(t * 8) * 0.13], tilt: 0.04 }),
    designe: (t) => ({ aL: [0.7, 0.9], aR: [1.45, 1.7 + Math.sin(t * 8) * 0.1] }), saute: (t) => ({ hop: Math.abs(Math.sin(t * 9)) * 48, aL: [2.3, 2.7 + Math.sin(t * 9) * 0.2], aR: [2.3, 2.7 - Math.sin(t * 9) * 0.2] }), hausse: () => ({ aL: [0.9, 2.0], aR: [0.9, 2.0], tilt: 0.1 }), ailes: (t) => ({ aL: [1.5, 1.9 + Math.sin(t * 22) * 0.35], aR: [1.5, 1.9 + Math.sin(t * 22) * 0.35] }),
    reflechit: (t) => ({ aL: [0.5, 1.0], aR: [0.7, 2.75], tilt: 0.1 + Math.sin(t * 2) * 0.03 }), traine: (t) => ({ walk: t * 5, lean: 0.12, tilt: 0.16 + Math.sin(t * 4) * 0.06, aL: [0.15, 0.05], aR: [0.15, 0.05] }), pousse: (t) => ({ walk: t * 9, lean: 0.22, aL: [-0.9, -1.2], aR: [1.3, 1.5] }),
    court: (t) => { const w = t * 17; return { walk: w, lean: 0.3, hop: Math.abs(Math.sin(w)) * 26, aL: [1.1 + Math.sin(w) * 0.9, 1.9 + Math.sin(w) * 0.7], aR: [1.1 - Math.sin(w) * 0.9, 1.9 - Math.sin(w) * 0.7] }; },
  };
  const ROUGE = "#ff5a3c", BLEU = "#3fa9f5", OR2 = "#ffc93d", VERT = "#7ed957", SOL = [0.5, -0.12, 0.34];
  const COUL = { rouge: ROUGE, bleu: BLEU, or: OR2, vert: VERT, blanc: "#fff", rose: "#ff8a70", ciel: "#8fd0ff" };
  const K = cales.cues, quand = (q, d) => (q === undefined ? d : typeof q === "number" ? q : (() => { if (!(q in K)) throw new Error("repère inconnu : @" + q); return K[q]; })());
  const val = (v, t, u) => (typeof v === "function" ? v(t, K, u) : v);

  function personnage(e, t, deb, dec) {
    let o = { ...e }; for (const [q, m] of Object.entries(e.puis || {})) if (t >= quand(q)) o = { ...o, ...m, depuis: quand(q) };
    const y = val(o.y, t) ?? dec.sol ?? 1650, x = val(o.x, t), k = (o.taille || 1) * (dec.taille || 1);
    if (o.p === "chien") return chien(x, y + 12, 1.32 * k, t * 17);
    const { k: kc = 1, ...f } = CAST[o.p], h = HUMEUR[o.humeur || "sourit"], g = GESTE[o.geste || "repos"](t), u = t - (o.depuis ?? -9);
    man({ sun: SOL, own: 1, ...f, bib: o.dossard, habit: o.habit ? CAST[o.habit].habit : f.habit, bird: o.tenue === "poulet", x, y, s: 1.8 * k * kc, eyes: h[0], mouth: h[1], look: val(o.vers, t) || [0, 0], sq: 1 + kick(u, 0.16), ...g });
    if (o.humeur === "panique" || o.humeur === "inquiet" || o.humeur === "epuise") sweat(x + 20, y - 640 * k * kc, t);
  }

  // ---------- éléments à montrer ----------
  const MONTRE = {
    carte: (e, t, u, k) => carton(e.x ?? 540, e.y ?? 400, k * (e.taille || 1), val(e.haut, t, u), val(e.val, t, u), COUL[val(e.coul, t, u)] || "#fff", e.large || 470),
    texte: (e, t, u, k) => { c.save(); c.translate(e.x ?? 540, e.y ?? 400); c.scale(k, k); txt(val(e.val, t, u), 0, 0, e.taille || 90, COUL[e.coul] || "#fff", 0.18); c.restore(); },
    coche: (e, t, u, k) => coche(e.x, e.y, k * (e.taille || 1)), croix: (e, t, u, k) => cross(e.x, e.y, k * 2 * (e.taille || 1), ROUGE, 24),
    confettis: (e, t) => confetti(50, t, 200, 1900), pouf: (e, t, u) => { pouf(u, e.x, e.y ?? 1370, e.taille || 1.1); plumes(e.plumes ?? 0, u, e.x, (e.y ?? 1370) - 70); },
    // grille de n ronds dont certains sont colorés : probabilités, proportions
    grille: (e, t, u) => { const n = e.n, m = e.colonnes || 10, d = (e.largeur || 760) / m, x0 = (e.x ?? 540) - (d * (m - 1)) / 2; for (let i = 0; i < n; i++) { const g = e.groupes.find((q) => i < q[0]) || [0, "blanc"], q = back(seg(u, i * (0.6 / n), i * (0.6 / n) + 0.2)); if (q <= 0) continue; c.beginPath(); c.arc(x0 + (i % m) * d, (e.y ?? 420) + Math.floor(i / m) * d, d * 0.38 * q, 0, 7); c.fillStyle = COUL[g[1]]; c.fill(); line(INK, Math.max(3, d * 0.08)); } },
    // barres qui montent : [nom, valeur entre 0 et 1, couleur, étiquette]
    barres: (e, t, u) => { const B = e.barres, w = 760 / B.length, b = (e.y ?? 960); B.forEach(([nom, v, col, et], i) => { const q = back(seg(u, i * 0.18, i * 0.18 + 0.45)), h = Math.max(1, (e.haut || 520) * v * q), x = 160 + i * w; if (q <= 0) return; bloc(x + w * 0.14, b - h, w * 0.72, h, COUL[col], ""); txt(et ?? "", x + w / 2, b - h - 50, 64, COUL[col]); txt(nom, x + w / 2, b + 46, 44, "#fff"); }); },
    pile: (e, t) => { const im = images.pile, h = e.taille || 1200, w = (h * im.width) / im.height, n = 60; for (let i = 0; i < n; i++) { const q = 1 - (i + 0.5) / n; c.drawImage(im, 0, (i * im.height) / n, im.width, im.height / n, e.x - w / 2 + Math.sin(t * 2.5 + q * 2.4) * 30 * q * q, (e.y ?? 1690) - h + (i * h) / n, w, h / n + 1); } },
  };
  const coche = (x, y, k) => { if (k <= 0) return; c.lineCap = c.lineJoin = "round"; for (const [cc, w] of [[INK, 44], [VERT, 24]]) { poly([[x - 58 * k, y], [x - 14 * k, y + 46 * k], [x + 66 * k, y - 52 * k]]); line(cc, w * k); } };
  function bloc(x, y, w, h, col, s, z = 46) { if (w < 4 || h < 2) return; c.beginPath(); c.roundRect(x + 4, y, w - 8, h, Math.min(12, h / 2)); c.fillStyle = col; c.fill(); line(INK, 7); if (s) txt(s, x + w / 2, y + h / 2 + 2, z, "#fff", 0.2); }

  // ---------- sous-titres et appel ----------
  function sousTitre(t, plan, premier) {
    const i = cales.caps.findIndex((q) => t >= q[0] && t < q[1]); if (i < 0) return; const [a, , s] = cales.caps[i], L = s.split("~"), hot = s.includes("*"), k = seg(t, a, a + 0.14);
    let f = premier ? 92 : 80; c.font = `800 ${f}px Montserrat`; const w = Math.max(...L.map((q) => c.measureText(q.replace("*", "")).width)); if (w > 850) f *= 850 / w; const zm = Math.min(1.35, 1000 / Math.min(w, 850)); // un mot fort ne sort jamais du cadre
    const z = a <= 0 ? 1 : hot ? lerp(zm, 1, k * k * k) : lerp(0.8, 1, back(k));
    const y0 = plan.capY ?? 1333; L.forEach((q, j) => { c.save(); c.translate(540, y0 + j * f * 1.08); c.scale(z, z); txt(q.replace("*", ""), 0, 0, f, q.startsWith("*") ? OR2 : "#fff", 0.22); c.restore(); });
  }
  function appel(t) {
    const a = quand(film.appel ?? "appel"), P = (s, y, z, col, d) => { const k = back(seg(t, a + d, a + d + 0.28)); if (k <= 0) return; c.save(); c.translate(540, y); c.scale(k, k); txt(s, 0, 0, z, col, 0.2); c.restore(); };
    P("Trouve la solution", 345, 76, "#fff", 0.05); P("et explore plus de défis sur", 422, 46, "#fff", 0.25); P("ximaths.fr", 526, 134, OR2, 0.45); P("Exercice " + film.exercice, 628, 52, "#fff", 0.8);
  }

  const outils = { K, W, H, INK, COUL, lerp, seg, io, out, back, kick, hash, cl, txt, carton, bloc, coche, cross, line, poly, tinted, confetti, man, pouf, plumes, perso: (e, t) => personnage(e, t, 0, {}) }; Object.assign(outils, accessoires(outils));
  return (t) => {
    T = t; c = main; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.imageSmoothingQuality = "medium"; c.fillStyle = "#0b0a12"; c.fillRect(0, 0, W, H); outils.c = c;
    let i = cales.plans.length - 1; while (i > 0 && t < cales.plans[i]) i--; const plan = film.plans[i], deb = cales.plans[i], fin = cales.plans[i + 1] ?? cales.fin, u = t - deb, dec = DECORS[plan.decor], im = images[plan.decor];
    if (!dec) throw new Error("décor inconnu : " + plan.decor);
    c.save(); const cam = plan.camera || {}, ch = quand(cam.choc, -9), z = lerp(cam.de ?? 1.02, cam.a ?? 1.07, seg(t, deb, fin)) + (i ? 0.05 * (1 - out(seg(u, 0, 0.3))) : 0) + 0.05 * Math.exp(-7 * Math.max(0, t - ch)) * (t > ch ? 1 : 0), sh = t > ch && t < ch + 0.28 ? 16 : 0, f = Math.floor(t * 30), fx = cam.x ?? 540, fy = cam.y ?? 1050;
    c.translate(fx + (hash(f) - 0.5) * sh, fy + (hash(f + 9) - 0.5) * sh); c.scale(z, z); c.translate(-fx, -fy);
    if (im.width / im.height > 1) { const L = (im.width * (H + 40)) / im.height; c.drawImage(im, -((plan.depart ?? 60) + (plan.defile || 0) * u) % (L - W - 60), -20, L, H + 40); } else c.drawImage(im, -12, -21, W + 24, H + 42);
    const vis = (e) => t >= quand(e.des, deb) && t < quand(e.jusqua, 1e9), montre = (e) => { if (!vis(e)) return; const d = quand(e.des, deb), q = t - d; outils.c = c; if (typeof e === "function") return; MONTRE[e.type](e, t, q, d <= deb && i === 0 ? 1 : back(seg(q, 0, 0.28)) * (e.secoue && t > quand(e.secoue) ? 1 + kick(t - quand(e.secoue), 0.3) : 1)); };
    if (plan.dessin) plan.dessin(outils, t, u); (plan.montre || []).filter((e) => !e.devant).forEach(montre);
    const troupe = () => (plan.qui || []).filter(vis).forEach((e) => personnage(e, t, deb, dec)); if (dec.teinte && plan.qui) tinted(dec.teinte[0], dec.teinte[1], troupe); else troupe();
    (plan.montre || []).filter((e) => e.devant).forEach(montre); if (plan.dessus) plan.dessus(outils, t, u); c.restore();
    sousTitre(t, plan, i === 0); if (t >= quand(film.appel ?? "appel")) appel(t);
  };
}
