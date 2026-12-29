/* Le vestiaire, style « décor 3D + stickman habillé ».
   Tout le dessin est une fonction pure du temps t (secondes). */
(() => {
  const main = document.getElementById("world").getContext("2d");
  let c = main; // contexte courant (écran, calque teinté ou vignette de foule)
  const W = 1080, H = 1920, PI = Math.PI, INK = "#15120f", SKIN = "#ffffff", RED = "#f4592f";
  const IMG = (id) => document.getElementById(id);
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

  // ---------- les dix invités ----------
  const COATS = [
    { f: "#3f7fc4", pat: "stripe", len: 150, w: 78 }, { f: "#2f8a5b", pat: "check", len: 176, w: 88 },
    { f: RED, pat: "button", len: 164, w: 80 }, { f: "#f2b632", pat: "dot", len: 146, w: 82 },
    { f: "#3a3f5c", pat: "button", len: 182, w: 94 }, { f: "#8a4fa8", pat: "check", len: 168, w: 76 },
    { f: "#e58aa8", pat: "stripe", len: 150, w: 80 }, { f: "#2a9d9a", pat: "dot", len: 172, w: 84 },
    { f: "#c9ad86", pat: "button", len: 144, w: 84 }, { f: "#8c3a34", pat: "stripe", len: 162, w: 82 },
  ];
  const SHIRT = [["#dfe6ee", "plain"], ["#c8d3bd", "plain"], ["#f4f1ea", "sailor"], ["#e9d5c0", "plain"], ["#b9c4d6", "plain"], ["#e4dcea", "plain"], ["#d8e3e0", "plain"], ["#efe2c4", "plain"], ["#d9d3cc", "plain"], ["#cfdbe8", "plain"]];
  const LOOK = [
    { hair: "bun", hc: "#8b8f9c" }, { hair: "bald", hc: "#a9a7a5", mo: "#a9a7a5" }, { hair: "tuft", hc: "#5a2f1a" }, { hair: "curly", hc: "#e9b13c" }, { hair: "beanie", hc: "#2c3350", mo: "#3a2618" },
    { hair: "long", hc: "#a63c1e" }, { hair: "bob", hc: "#1f1b22" }, { hair: "bald", hc: "#6b4a30", mo: "#d9822b" }, { hair: "curly", hc: "#4a2c1c", gl: 1 }, { hair: "long", hc: "#e8c15a" },
  ];
  const SIZE = [0.84, 1.1, 1.02, 0.8, 1.26, 1.06, 0.92, 1.04, 0.82, 1.0];
  const WEARS = [4, 8, 3, 5, 2, 0, 9, 6, 7, 1]; // un vrai dérangement : personne n'a le sien
  const COLX = [118, 326, 536, 738, 948];
  const POS = SIZE.map((_, i) => (i < 5 ? [COLX[i], 1745, 0.94] : [150 + (i - 5) * 194, 1272, 0.74]));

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
    if (st.pat === "sailor") { c.fillStyle = "#33518a"; for (let y = top + 26; y < bot; y += 25) c.fillRect(x - w, y, w * 2, 9); }
    if (st.pat === "dot") { c.fillStyle = l; for (let y = top + 24 * k, r = 0; y < bot; y += 27 * k, r++) for (let q = -4; q <= 4; q++) { c.beginPath(); c.arc(x + (q + (r % 2) / 2) * 30 * k, y, 5.5 * k, 0, 7); c.fill(); } }
    if (st.pat === "check") { for (let y = top + 24 * k; y < bot; y += 36 * k) c.fillRect(x - w, y, w * 2, 7 * k); for (let q = -4; q <= 4; q++) c.fillRect(x + q * 32 * k + 12 * k, top - 10, 7 * k, bot - top + 20); }
    if (st.pat !== "sailor" && st.pat !== "plain") {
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
    const { x, y, s = 1, lean = 0, sq = 1, hop = 0, eyes = "dot", mouth = "smile", look = [0, 0], tilt = 0, coatOf = null, open = 0, seed = 1, who = 0, hat = 0, own = 1 } = p;
    const r = rig(p), lw = 7.6 * Math.pow(s, -0.25); shadow(p, r);
    c.save(); c.lineCap = c.lineJoin = "round"; c.translate(x, y - hop); c.scale(s / Math.sqrt(sq), s * sq);
    const br = 1 + Math.sin(T * 2.6 + seed * 1.9) * 0.008; c.scale(1, br); // respiration
    for (const [i, f] of feet(p).entries()) { // jambes et bottines
      const sd = i ? 1 : -1; c.beginPath(); c.moveTo(r.n[0] * 0.25 + sd * 20, -98); c.quadraticCurveTo(sd * 30, -54, f[0], f[1] - 16); line(INK, 10);
      c.beginPath(); c.moveTo(f[0] - 11, f[1] - 30); c.lineTo(f[0] + 11, f[1] - 30); c.lineTo(f[0] + 11, f[1] - 14); c.quadraticCurveTo(f[0] + 34, f[1] - 13, f[0] + 32, f[1]); c.lineTo(f[0] - 12, f[1]); c.closePath(); c.fillStyle = "#4b3226"; c.fill(); line(INK, 5.5);
    }
    if (LOOK[who].hair === "long") { c.save(); c.translate(...r.hd); c.rotate(tilt + lean * 0.25); longHair(LOOK[who].hc, lw); c.restore(); }
    const top = -236, sc = coatOf === null ? 1 : SIZE[coatOf] / own, st = coatOf === null ? null : COATS[coatOf];
    if (!st || sc < 1 || open > 0) cloth(r.n[0], top, -86, 76, { f: SHIRT[who][0], pat: SHIRT[who][1] }, 1, false, lw);
    if (st) {
      const bot = Math.min(-8, top + st.len * (sc < 1 ? sc * 0.86 : sc * 1.08)), w = st.w * (sc < 1 ? Math.max(0.93, sc) : sc) + (sc < 1 ? 6 : 4);
      if (open < 0.02) cloth(r.n[0], top, bot, w, st, cl(sc, 0.72, 1.3), coatOf % 2 === 1, lw);
      else for (const [sd, a] of [[-1, r.L], [1, r.R]]) { // pans du manteau tenus ouverts
        const h = a[2], o = open, x0 = r.n[0] + sd * lerp(4, 30, o);
        c.beginPath(); c.moveTo(r.n[0] + sd * 10, top - 4); c.lineTo(r.n[0] + sd * 38, top); c.quadraticCurveTo(lerp(r.n[0] + sd * w, h[0], o), lerp(top + 60, h[1] - 34, o), lerp(r.n[0] + sd * w, h[0] + sd * 10, o), lerp(bot - 40, h[1] + 8, o)); c.quadraticCurveTo(lerp(r.n[0] + sd * w, h[0] + sd * 6, o), bot - 10, lerp(r.n[0] + sd * w * 0.8, h[0] - sd * 16, o), bot + 8); c.lineTo(x0, bot); c.closePath();
        const g = c.createLinearGradient(r.n[0], 0, h[0], 0); g.addColorStop(0, "#8f2412"); g.addColorStop(1, RED); c.fillStyle = g; c.fill(); line(INK, lw);
      }
    }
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
  const layer = document.createElement("canvas"); layer.width = W; layer.height = H; const lc = layer.getContext("2d");
  function tinted(col, a, fn) {
    const m = main.getTransform(); lc.setTransform(1, 0, 0, 1, 0, 0); lc.globalCompositeOperation = "source-over"; lc.globalAlpha = 1; lc.clearRect(0, 0, W, H); lc.setTransform(m);
    c = lc; fn(); c = main; lc.setTransform(1, 0, 0, 1, 0, 0); lc.globalCompositeOperation = "source-atop"; lc.globalAlpha = a; lc.fillStyle = col; lc.fillRect(0, 0, W, H);
    c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(layer, 0, 0); c.restore();
  }
  // caméra : décor et personnages bougent ensemble
  function stage(id, z, fx = 540, fy = 1000, shake = 0) {
    const f = Math.floor(T * 30); c.translate(fx + (hash(f) - 0.5) * shake, fy + (hash(f + 9) - 0.5) * shake); c.scale(z, z); c.translate(-fx, -fy);
    c.drawImage(IMG(id), -12, -21, W + 24, H + 42);
  }
  function pile(x, y, h, wob, dark = 0) { // tour d'assiettes 3D qui ondule, découpée en tranches
    const im = IMG("im-pile"), iw = im.naturalWidth, ih = im.naturalHeight, n = 60, w = (h * iw) / ih;
    c.save(); c.beginPath(); c.ellipse(x + h * 0.05, y - 6, w * 0.42, 20, 0, 0, 7); c.fillStyle = "rgba(14,8,34,0.4)"; c.fill();
    for (let i = 0; i < n; i++) { const u = 1 - (i + 0.5) / n, dx = (Math.sin(T * 2.5 + u * 2.4) * 0.6 + Math.sin(T * 1.4) * 0.6) * wob * u * u; c.drawImage(im, 0, (i * ih) / n, iw, ih / n, x - w / 2 + dx, y + 14 - h + (i * h) / n, w, h / n + 1); } c.restore();
  }
  function hang(o, x, y, k, sw) { c.save(); c.translate(x, y); c.rotate(sw); c.scale(k, k); c.lineCap = c.lineJoin = "round"; c.beginPath(); c.moveTo(0, -14); c.lineTo(0, 8); line(INK, 6); cloth(0, 10, 10 + COATS[o].len, COATS[o].w * 0.86, COATS[o], 1, o % 2 === 1, 8); c.restore(); }
  function txt(s, x, y, size, col, halo = 0.22) { c.font = `800 ${size}px Montserrat`; c.textAlign = "center"; c.textBaseline = "middle"; c.lineJoin = "round"; if (halo) { c.strokeStyle = INK; c.lineWidth = size * halo; c.strokeText(s, x, y + 2); } c.fillStyle = col; c.fillText(s, x, y); }
  function cross(x, y, k, col, w) { if (k <= 0) return; c.lineCap = "round"; for (const [cc, ww] of [[INK, w * 1.9], [col, w]]) { poly([[x - 26 * k, y - 26 * k], [x + 26 * k, y + 26 * k]]); line(cc, ww); poly([[x + 26 * k, y - 26 * k], [x - 26 * k, y + 26 * k]]); line(cc, ww); } }
  const confetti = (n, t, y0, y1) => { const cs = ["#ffd25a", "#ff6b4a", "#4fb3e8", "#8fd16a", "#fff"]; for (let i = 0; i < n; i++) { const u = (hash(i) + t * (0.12 + hash(i + 3) * 0.12)) % 1; c.save(); c.translate(hash(i + 7) * W + Math.sin(t * 2 + i) * 24, lerp(y0, y1, u)); c.rotate(t * 3 + i); c.fillStyle = cs[i % 5]; c.fillRect(-8, -4 * Math.abs(Math.sin(t * 5 + i)) - 1, 16, 8 * Math.abs(Math.sin(t * 5 + i)) + 2); c.restore(); } };

  // ---------- plans ----------
  const HOOKS = [5, 8, 0, 6, 2, 9, 3, 7, 1, 4], hats = [1, 0, 0, 0, 0, 0, 1, 0, 0, 1], ORDER = [5, 6, 7, 8, 9, 0, 1, 3, 4, 2];
  let only = -1;
  const VS = [0.5, -0.1, 0.3]; // ombre du vestiaire
  function guests(fn) { for (const i of ORDER) if (only < 0 || only === i) man({ x: POS[i][0], y: POS[i][1], s: SIZE[i] * POS[i][2], own: SIZE[i], seed: i + 1, who: i, hat: hats[i], sun: VS, ...fn(i) }); }
  const rackCoats = () => HOOKS.forEach((o, i) => hang(o, 115 + i * 94.4, 766, 0.5 + SIZE[o] * 0.12, Math.sin(T * 1.7 + i * 1.9) * 0.04));

  function s0(t) { // Léo, le pari, la vaisselle
    stage("bg-cuisine", 1.04 + t * 0.022, 520, 1000); c.save();
    pile(905, 1690, 1330, 46);
    const g = t - 1.65, b = Math.sin(t * 9) * 0.05;
    tinted("#ff9a4a", 0.07, () => { man({ x: 430, y: 1560, s: 1.98, own: 1.02, who: 2, seed: 3, sun: [0.5, -0.12, 0.36], sq: 1 - (g > 0 ? 0.13 * Math.exp(-5 * g) * Math.cos(g * 16) : 0), eyes: "wide", mouth: t < 1.65 ? "wavy" : "jaw", look: t < 0.7 ? [0, 0] : [1, -0.45 + Math.sin(t * 4) * 0.4], tilt: b,
      aL: [0.7, 0.45 + b * 3], aR: t < 1.5 ? [0.75, 0.5 - b * 3] : [1.5, 2.5 + b * 4] }); });
    sweat(330, 850, t); c.restore();
  }
  function s1(t) { // t : 0 fête, 1.5 panne, jusqu'à 2.8
    const on = t < 1.5 || (t > 1.57 && t < 1.65);
    if (on) { stage("bg-vestiaire", 1 + t * 0.02); rackCoats(); tinted("#ff9a4a", 0.09, () => guests((i) => {
      const b = Math.sin(t * (7 + hash(i) * 2) + i * 2.1), up = i % 3 === 0;
      if (i === 2) return { eyes: "happy", mouth: "grin", hop: Math.abs(b) * 14, aL: [0.5, 1.0 + b * 0.2], aR: [2.3, 2.75 + b * 0.25], tilt: 0.06 * b };
      return { eyes: i % 2 ? "happy" : "dot", mouth: i % 2 ? "grin" : "smile", hop: Math.abs(b) * 18, tilt: b * 0.08, aL: up ? [2.2, 2.6 + b * 0.3] : [0.6, 1.2 + b * 0.3], aR: [0.5 + hash(i) * 1.5, 1.6 + b * 0.35] }; })); confetti(46, t, 500, 1900); }
    else darkRoom(t, 0);
  }
  function darkRoom(t, k) { // silhouettes bleutées et yeux qui brillent
    stage("bg-noir", 1.03); if (k >= 1) return;
    const at = (i) => [lerp(POS[i][0], 540, io(k)), lerp(POS[i][1], 1480, io(k))], lk = (i) => { if (k > 0) return [Math.sign(540 - POS[i][0]), 0]; const st = Math.floor((t + hash(i + 5) * 0.35) * 2.4) + i * 7; return [(hash(st) - 0.5) * 2, (hash(st + 50) - 0.5) * 1.2]; };
    tinted("#14225c", 0.8, () => guests((i) => ({ x: at(i)[0], y: at(i)[1], sun: null, eyes: "shut", mouth: "flat", hat: hats[i], aL: k > 0 ? [1.3, 1.6] : [0.4, 0.2], aR: k > 0 ? [1.3, 1.6] : [0.4, 0.2], walk: k > 0 ? t * 18 : 0 })));
    for (const i of ORDER) { const s = SIZE[i] * POS[i][2]; eyesOnly(at(i)[0], at(i)[1] + HY * s, s, lk(i), t < 1.72 + hash(i + 5) * 0.35 ? "shut" : "wide", i + 1); }
  }
  function s2(t) { // bagarre dans le noir, t de 0 à 2.5
    darkRoom(t + 3, seg(t, 0, 0.45)); const R = 350 * spring(t - 0.18, 1.6, 6) * (1 + seg(t, 2.25, 2.5) * 0.25), cx = 540 + Math.sin(t * 23) * 10, cy = 1120 + Math.cos(t * 19) * 10; if (R < 5) return;
    for (let i = 0; i < 9; i++) { const u = (t - 0.4 - i * 0.2) / 1.0; if (u < 0 || u > 1) continue; const a = -PI / 2 + (((i * 5) % 9) / 8 - 0.5) * 2.7, d = 230 + 820 * u; c.save(); c.translate(cx + Math.cos(a) * d, cy + Math.sin(a) * d + 620 * u * u); c.rotate((hash(i) - 0.5) * 14 * u); hang(i === 4 ? 2 : i, 0, -80, 1.15, 0); c.restore(); }
    c.lineCap = "round";
    for (let i = 0; i < 8; i++) { const f = Math.floor(t * 9) + i * 11; if (hash(f) < 0.4) continue; const a = (i / 8) * 2 * PI + hash(f + 1) * 0.6, p = (r, o = 0) => [cx + Math.cos(a + o) * R * r, cy + Math.sin(a + o) * R * r]; poly([p(0.8), p(1.15, 0.18), p(1.36)]); line(INK, 15); poly([p(0.8), p(1.15, 0.18), p(1.36)]); line("#6f7fb8", 5); c.beginPath(); c.arc(...p(1.36), 19, 0, 7); c.fillStyle = "#e8ebff"; c.fill(); line(INK, 8); }
    const puffs = []; for (let i = 0; i < 13; i++) { const f = Math.floor(t * 10), a = (i / 13) * 2 * PI + t * 0.9; puffs.push([cx + Math.cos(a) * R * 0.72, cy + Math.sin(a) * R * 0.6, R * (0.3 + 0.09 * hash(i + f * 3))]); }
    for (const p of puffs) { c.beginPath(); c.arc(p[0], p[1], p[2] + 11, 0, 7); c.fillStyle = INK; c.fill(); }
    for (const p of puffs) { const g = c.createRadialGradient(p[0] - p[2] * 0.3, p[1] - p[2] * 0.4, 2, p[0], p[1], p[2]); g.addColorStop(0, "#b9c3ec"); g.addColorStop(1, "#5a659c"); c.beginPath(); c.arc(p[0], p[1], p[2], 0, 7); c.fillStyle = g; c.fill(); }
    c.beginPath(); c.ellipse(cx, cy, R * 0.72, R * 0.56, 0, 0, 7); const g = c.createRadialGradient(cx - 80, cy - 90, 10, cx, cy, R * 0.75); g.addColorStop(0, "#a3aedf"); g.addColorStop(1, "#5a659c"); c.fillStyle = g; c.fill();
    for (let i = 0; i < 5; i++) { const f = Math.floor(t * 6 + i * 0.5), a = i * 1.26 + hash(f * 3 + i) * 0.9, r = R * (0.28 + 0.2 * hash(f + i * 9)), x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r; if (i < 2) { c.beginPath(); for (let u = 0; u < 13; u += 0.4) c.lineTo(x + Math.cos(u + t * 9) * u * 6, y + Math.sin(u + t * 9) * u * 6); line(INK, 9); } else eyesOnly(x, y, 1.5, [hash(f) - 0.5, 0], "wide", 99); }
  }
  function wrongCoats(t) { // la lumière revient : personne n'a le bon
    guests((i) => {
      const u = t - 8.6 - hash(i + 20) * 0.4, pop = u > 0 ? 1 + kick(u) : 0.93, b = Math.sin(t * 2.2 + i * 1.7) * 0.05, base = { coatOf: WEARS[i], sq: pop, hat: 0 };
      if (i === 2) return { ...base, sq: pop + kick(t - 12.6, 0.12), eyes: "wide", mouth: t < 9.2 ? "flat" : t < 12.55 ? "wavy" : "jaw", look: t < 9.6 ? [0, 1] : t < 11.2 ? [Math.sin(t * 5), -0.4] : [1, -0.1], aL: [0.9, 0.6 + b], aR: [0.9, 0.6 - b] };
      if (i === 4) { const no = t > 12.5, h = out(seg(t, 12.5, 12.75)) * (1 - 0.35 * seg(t, 13.2, 13.5)); return { ...base, sq: pop + (no ? kick(t - 12.5, 0.12) : 0), eyes: t > 11.2 ? "wide" : "dot", mouth: no ? "wavy" : t > 11.2 ? "flat" : "smile", look: no ? [-1, 0.1] : t > 11.9 ? [0, 1] : t > 11.2 ? [Math.sin(t * 9), 0] : [0, 1], aL: [0.7 + h * 0.3, 0.4 + h * 1.9], aR: [0.7 + h * 0.3, 0.4 + h * 1.8] }; }
      return { ...base, eyes: u < 0 ? "dot" : i % 3 ? "wide" : "dot", mouth: u < 0 ? "flat" : ["wavy", "o", "flat", "jaw"][i % 4], look: u < 0.75 + hash(i) * 0.5 ? [0, 1] : [(hash(i + Math.floor(t * 1.3)) - 0.5) * 2, 0], aL: [0.5 + hash(i) * 0.6, 0.3 + hash(i + 2) * 0.9 + b], aR: [0.4 + hash(i + 3) * 0.7, 0.3 + hash(i + 4) * 1.1 - b] };
    });
  }
  const CHECK = [5, 6, 7, 8, 9, 0, 1, 3, 2], topOf = (i) => POS[i][1] - (i === 2 ? 440 : 412) * SIZE[i] * POS[i][2];
  function s3(t) { // le verdict, un par un, puis gros plan sur le dernier espoir
    const pu = io(seg(t, 11.15, 11.6)), q = 1 + 0.72 * pu, hit = t > 12.5 ? 26 * Math.exp(-6 * (t - 12.5)) : 0;
    c.save(); stage("bg-vestiaire", q, lerp(540, 1062, pu), lerp(960, 1790, pu), hit);
    tinted("#ff9a4a", 0.08, () => wrongCoats(t));
    CHECK.forEach((i, n) => cross(POS[i][0], topOf(i), 0.95 * back(seg(t, 9.35 + n * 0.2, 9.55 + n * 0.2)), "#ff3b30", 13));
    if (pu > 0) { c.globalAlpha = 0.62 * pu; c.fillStyle = "#120a1c"; c.fillRect(-400, -400, 2000, 2800); c.globalAlpha = 1; only = 4; wrongCoats(t); only = -1; cross(POS[4][0], topOf(4) - 6, 1.7 * back(seg(t, 12.5, 12.72)), "#ff3b30", 24); }
    c.restore(); const f = 1 - seg(t, 8.5, 8.8); if (f > 0) { c.globalAlpha = f * 0.8; c.fillStyle = "#fff3d8"; c.fillRect(0, 0, W, H); c.globalAlpha = 1; }
  }
  // La foule : 100 x 100 = 10 000 invités, posés au sol avec la perspective exacte du décor.
  const TH = Math.atan2(12.5, 20.4), FO = 960 / Math.tan((25 * PI) / 180), SP = [];
  const ground = (X, Y) => { const dy = Y + 17, up = dy * Math.sin(TH) - 13 * Math.cos(TH), de = dy * Math.cos(TH) + 13 * Math.sin(TH); return [540 + (FO * X) / de, 960 - (FO * up) / de, FO / de]; };
  function sprites() { if (SP.length) return; const keep = c, kt = T; T = 1; for (let i = 0; i < 20; i++) { const cv = document.createElement("canvas"); cv.width = 150; cv.height = 190; c = cv.getContext("2d"); const w = i % 10; man({ x: 66, y: 178, s: 0.42, who: w, own: 1, coatOf: w === 2 ? 9 : (w * 3 + 4 + (i > 9 ? 1 : 0)) % 10 === 2 ? 6 : (w * 3 + 4 + (i > 9 ? 1 : 0)) % 10, eyes: i % 3 ? "wide" : "happy", mouth: ["smile", "grin", "o"][i % 3], hat: i % 4 === 1, sun: [0.55, 0.16, 0.3], aL: i > 9 ? [2.3, 2.7] : [0.5, 0.6], aR: i > 9 ? [2.2, 2.8] : [0.6, 0.4] }); SP.push(cv); } c = keep; T = kt; }
  function crowd(t, ola) {
    sprites(); for (let r = 0; r < 100; r++) for (let q = 0; q < 100; q++) {
      const h = hash(r * 100 + q + 3), X = (q - 49.5) * 0.25 + (hash(r * 131 + q * 17) - 0.5) * 0.1 + (r % 2 ? 0.0625 : -0.0625), Y = 12.3 - r * 0.207, [x, y0, k] = ground(X, Y); if (x < -40 || x > W + 40) continue;
      const wv = Math.sin(q * 0.16 - t * 7 + r * 0.05), hh = k * (0.42 + h * 0.08), y = y0 - Math.max(0, wv) * ola * hh * 0.45; if (y - hh > H) continue;
      c.drawImage(SP[(Math.floor(h * 97) % 10) + (ola > 0.2 && wv > 0.3 ? 10 : 0)], x - hh * 0.35, y - hh * 0.94, hh * 0.79, hh);
    }
  }
  function s4(t) { // la revanche
    const z = lerp(2.7, 1, out(seg(t, 13.6, 15.6))), ola = seg(t, 16.4, 16.8); c.save();
    stage("bg-place", z, 540, lerp(1500, 1000, seg(t, 13.6, 15.6))); tinted("#3650b8", 0.1, () => crowd(t, ola)); c.restore();
    if (t > 16.1) {
      const up = back(seg(t, 16.1, 16.55)), y = (1 - up) * 900, dn = Math.sin(t * 9), d = t > 21.2, im = IMG("im-caisse"); c.save(); c.translate(0, y);
      const cw = 900; c.drawImage(im, 400 - cw / 2, 1548, cw, (cw * im.naturalHeight) / im.naturalWidth); pile(915, 1960, 1500, 40);
      tinted("#3650b8", 0.1, () => man({ x: 400, y: 1690, s: 1.55, own: 1.02, who: 2, seed: 3, coatOf: 3, sun: [0.45, -0.06, 0.3], hop: d ? 0 : Math.abs(dn) * 40, sq: d ? 1 : 1 + dn * 0.03, eyes: d ? "wide" : "happy", mouth: d ? "flat" : "grin", look: d ? [0.9, -0.5] : [0, 0], tilt: d ? 0.05 : dn * 0.09, aL: d ? [0.7, 0.4] : [2.2 + dn * 0.12, 2.75 + dn * 0.2], aR: d ? [0.7, 0.4] : [2.3 - dn * 0.1, 2.7 + dn * 0.25] })); c.restore();
    }
  }
  function s5(t) { // le tableau du jeu télévisé
    const ko = t > 25.5, st = t - 25.5, win = t > 24 && !ko, d = Math.sin(t * 14); stage("bg-plateau", 1, 540, 900, ko ? 30 * Math.exp(-6 * st) : 0);
    const A = t >= 23.4 ? "36,8 %" : fake(t, 1), B = ko ? "36,8 %" : t < 23.4 ? fake(t, 2) : tease(t), col = ko ? "#ff7a45" : "#fff6dc", pz = 1 + (ko ? 0.22 * Math.exp(-5 * st) * Math.cos(st * 18) : 0);
    txt("10 invités", 538, 530, 42, "#ffd98a", 0); txt(A, 538, 632, 122 * (ko ? pz : 1), col, 0); txt("10 000 invités", 538, 772, 42, "#ffd98a", 0); txt(B, 538, 874, 122 * pz, col, 0);
    confetti(30, t, 300, 1900); const go = t - 25.7;
    tinted("#ff9a5a", 0.08, () => {
      man({ x: 800, y: 1590, s: 1.34, own: 1.26, who: 4, seed: 5, coatOf: 2, sun: VS, sq: 1 + kick(go, 0.1), eyes: go > 0 ? "wide" : "dot", mouth: go > 0 ? "wavy" : "flat", look: [-0.4, -0.9], tilt: -0.06, aL: go > 0 ? [0.8, 2.6] : [0.7, 0.4], aR: [0.7, 0.4] });
      man({ x: 330, y: 1620, s: 1.3, own: 1.02, who: 2, seed: 3, coatOf: 3, sun: VS, sq: 1 + kick(st, 0.2), hop: win ? Math.abs(d) * 50 : 0, tilt: win ? d * 0.1 : 0, eyes: win ? "happy" : "wide", mouth: ko ? "jaw" : win ? "grin" : "wavy", look: [0.35, -1], aL: ko ? [1.2, 2.5] : win ? [2.2, 2.7 + d * 0.3] : [0.7, 0.5], aR: ko ? [1.2, 2.5] : win ? [2.3, 2.7 - d * 0.3] : [0.7, 0.5] });
    });
  }
  const PIV = [530, 610], HALF = 262;
  const brass = (x0, x1) => { const g = c.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, "#fff0b8"); g.addColorStop(0.35, "#e9a93a"); g.addColorStop(1, "#8a4d14"); return g; };
  function heap(x, y, k) { sprites(); let id = 0; [7, 6, 5, 4, 3, 2, 1].forEach((m, r) => { for (let i = 0; i < m; i++, id++) { const w = Math.abs(Math.sin(T * 5 + id * 2.4)) * 5, hh = 104 * k; c.drawImage(SP[(id * 7) % 20], x + (i - (m - 1) / 2) * 32 * k - hh * 0.35, y - r * 33 * k - w - hh * 0.92, hh * 0.79, hh); } }); }
  function s6(t) { // la balance ; t0 = 27.7
    const u = t - 27.7, rise = out(seg(u, 0.1, 0.7)), land = u - 3.25; stage("bg-musee", 1.02 + u * 0.004, 540, 1000);
    c.save(); c.globalCompositeOperation = "screen"; // rayons de soleil et poussière dans l'air
    for (const [x0, k] of [[255, 1], [835, 0.8]]) for (let i = 0; i < 2; i++) { const a = x0 - 120 + i * 135, g = c.createLinearGradient(a, 480, a - 330, 1650); g.addColorStop(0, "rgba(255,226,160,0)"); g.addColorStop(0.16, `rgba(255,226,160,${0.32 * k})`); g.addColorStop(1, "rgba(255,200,120,0)"); poly([[a, 480], [a + 105, 480], [a - 180, 1650], [a - 420, 1650]], true); c.fillStyle = g; c.fill(); }
    for (let i = 0; i < 40; i++) { c.beginPath(); c.arc(hash(i) * W + Math.sin(t * 0.6 + i) * 30, 500 + ((hash(i + 3) * 1100 + t * 22) % 1100), 2 + hash(i + 8) * 4, 0, 7); c.fillStyle = `rgba(255,235,190,${0.25 + 0.3 * Math.abs(Math.sin(t + i))})`; c.fill(); } c.restore();
    let ang = 0; if (land > 0) ang = 0.27 * spring(land, 0.9, 3.2); if (u > 6.9) ang = lerp(0.27, 0, io(seg(u, 6.9, 7.8))) - 0.12 * Math.exp(-1.9 * Math.max(0, u - 7.6)) * Math.sin(Math.max(0, u - 7.6) * 5.2);
    const dy = (1 - rise) * 1500, ends = [-1, 1].map((s) => [PIV[0] + s * HALF * Math.cos(ang), PIV[1] + s * HALF * Math.sin(ang) * 1.2]); c.save(); c.translate(0, dy); c.lineCap = c.lineJoin = "round";
    c.beginPath(); c.ellipse(PIV[0] + 90, 1500, 270, 34, 0, 0, 7); c.fillStyle = "rgba(14,8,34,0.32)"; c.fill();
    c.beginPath(); c.moveTo(PIV[0] - 15, PIV[1]); c.lineTo(PIV[0] - 22, 1430); c.quadraticCurveTo(PIV[0] - 40, 1470, PIV[0] - 165, 1480); c.lineTo(PIV[0] - 165, 1508); c.lineTo(PIV[0] + 165, 1508); c.lineTo(PIV[0] + 165, 1480); c.quadraticCurveTo(PIV[0] + 40, 1470, PIV[0] + 22, 1430); c.lineTo(PIV[0] + 15, PIV[1]); c.closePath(); c.fillStyle = brass(PIV[0] - 100, PIV[0] + 110); c.fill(); line(INK, 9);
    const pan = (e, front) => { const py = e[1] + 330; if (!front) { poly([[e[0] - 142, py], e, [e[0] + 142, py]]); line(INK, 8); poly([[e[0] - 142, py], e, [e[0] + 142, py]]); line("#f2c45c", 3); return; } c.beginPath(); c.moveTo(e[0] - 164, py); c.quadraticCurveTo(e[0], py + 92, e[0] + 164, py); c.quadraticCurveTo(e[0], py + 16, e[0] - 164, py); c.closePath(); c.fillStyle = brass(e[0] - 160, e[0] + 160); c.fill(); line(INK, 9); };
    ends.forEach((e) => pan(e, 0)); poly(ends); line(INK, 30); poly(ends); line("#e9a93a", 14); c.beginPath(); c.arc(...PIV, 27, 0, 7); c.fillStyle = "#ff7a45"; c.fill(); line(INK, 9);
    const e = ends[0], calm = u > 6.9, fl = land > 0 && !calm ? Math.max(0, Math.sin(cl(land / 0.55) * PI)) * 100 : 0;
    man({ x: e[0], y: e[1] + 342, s: 0.72, own: 1.02, who: 2, seed: 3, coatOf: 3, sun: null, hop: fl, eyes: "wide", mouth: !calm ? "wavy" : u < 7.9 ? "o" : "smile", look: [calm ? 0.2 : 1, calm ? 0 : 0.7], aL: fl > 5 ? [2.2, 2.7] : [0.8, 1.1 + Math.sin(t * 5) * 0.12], aR: fl > 5 ? [2.4, 2.8] : [0.7, 1.3 - Math.sin(t * 5) * 0.12] });
    pan(e, 1); c.restore();
    const r = ends[1], f = seg(u, 2.85, 3.25), sqh = land > 0 ? 1 - 0.3 * Math.exp(-7 * land) * Math.cos(land * 22) : 1.12; if (f > 0) { c.save(); c.translate(r[0], lerp(-40, r[1] + 344 + dy, f * f)); c.scale(1 / Math.sqrt(sqh), sqh); heap(0, 0, 1.12); c.restore(); } c.save(); c.translate(0, dy); pan(r, 1); c.restore();
    const lab = (s, x, y, k, col, z = 48) => { if (k <= 0) return; c.save(); c.translate(x, y); c.scale(k, k); txt(s, 0, 0, z, col); c.restore(); };
    lab("1 chance", e[0], e[1] + 446, back(seg(u, 2.6, 2.9)), "#fff", 44); lab("sur 10 000", e[0], e[1] + 496, back(seg(u, 2.8, 3.1)), "#fff", 44); lab("10 000", r[0], r[1] + 446, back(seg(u, 5.1, 5.4)), "#fff", 44); lab("invités", r[0], r[1] + 496, back(seg(u, 5.2, 5.5)), "#fff", 44); lab("= 1", PIV[0], PIV[1] - 110, back(seg(u, 7.4, 7.7)), "#ff7a45", 118);
  }
  function s7(t) { // l'aube : le manteau s'ouvre, le e en jaillit, puis l'appel
    const cta = io(seg(t, 42.6, 43.0)); stage("bg-rue", 1.02 + seg(t, 37.9, 47.5) * 0.05, 540, 900);
    const inn = back(seg(t, 37.9, 38.35)), ant = seg(t, 39.05, 39.3) * (1 - seg(t, 39.3, 39.4)), op = back(seg(t, 39.3, 39.65)), u = t - 39.3, o = cl(op) * (1 - out(seg(t, 42.45, 42.7)));
    const x = lerp(-300, lerp(540, 500, cta), inn), s = lerp(1.85, 1.5, cta), pt = back(seg(t, 43.6, 43.95)), w = Math.sin(t * 6) * 0.07, SUN = [0.55, 0.2, 0.34];
    if (t > 42.7) { const g = back(seg(t, 43.2, 43.65)), h = back(seg(t, 42.9, 43.35)); pile(165, 1700 + (1 - h) * 1100, 820, 34); tinted("#ff9a6a", 0.08, () => man({ x: 850 + (1 - g) * 500, y: 1590, s: 1.34, own: 1.26, who: 4, seed: 5, coatOf: 3, sun: SUN, eyes: "wide", mouth: "o", look: [-0.5, -1], tilt: -0.08, aL: [0.75, 0.5 + w], aR: [0.75, 0.6 - w] })); }
    tinted("#ff9a6a", 0.08, () => man({ x, y: 1610, s, own: 1.02, who: 2, seed: 3, coatOf: 2, open: o, sun: SUN, sq: (1 - ant * 0.12) * (1 + kick(u, 0.12)), eyes: t < 39 ? "dot" : t < 40.3 ? "wide" : "happy", mouth: t < 39.2 ? "smile" : t < 40.3 ? "o" : "grin", look: t < 39.3 ? [Math.sin(t * 5) * 0.8, 0.3] : [0.1, -0.9], walk: inn < 0.98 ? t * 16 : 0, aL: [lerp(0.8, 1.4, o), lerp(0.55, 1.25, o)], aR: [Math.max(lerp(0.8, 1.4, o), 1.85 * pt), Math.max(lerp(0.55, 1.25, o), (2.8 + w) * pt)] }));
    if (t > 39.32) { // le e : jaillit du manteau, puis se pose en haut
      const a = seg(t, 39.32, 39.75), r = io(seg(t, 40.0, 40.45)), gone = 1 - out(seg(t, 42.5, 42.75)), z = lerp(back(a) * 640, 250, r) * gone, ex = lerp(540, 806, r), ey = lerp(lerp(1270, 660, out(a)), 442, r), im = IMG("im-e");
      if (z > 2) { c.save(); c.translate(ex, ey); if (r < 1) { c.save(); c.rotate(t * 0.5); for (let i = 0; i < 14; i++) { c.rotate((2 * PI) / 14); poly([[0, 0], [-44, -1100], [44, -1100]], true); c.fillStyle = `rgba(255,226,150,${0.26 * a * (1 - r)})`; c.fill(); } c.restore(); } c.rotate(Math.sin(t * 2.2) * 0.05); c.drawImage(im, -z / 2, -z / 2, z, z); c.restore(); }
    }
  }
  function s8(t) { // coupure finale : la boucle repart
    stage("bg-noir", 1.03); const d = Math.floor((t - 47.5) * 4); eyesOnly(500, 1172, 1.5, [(hash(d) - 0.5) * 2, 0], t < 47.68 ? "shut" : "wide", 3); eyesOnly(850, 1199, 1.34, [-1, 0], t < 47.78 ? "shut" : "wide", 5);
  }
  const tease = (t) => Math.max(0.1, 60 * Math.pow(1 - seg(t, 23.4, 25.0), 3.2)).toFixed(1).replace(".", ",") + " %";
  const fake = (t, seed) => (5 + hash(Math.floor(t * 18) * 3.1 + seed) * 90).toFixed(1).replace(".", ",") + " %";

  window.drawFilm = (t) => {
    T = t; c = main; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.imageSmoothingQuality = "high"; c.fillStyle = "#0b0a12"; c.fillRect(0, 0, W, H); c.save();
    if (t < 3.2) s0(t); else if (t < 6.0) s1(t - 3.2); else if (t < 8.5) s2(t - 6); else if (t < 13.6) s3(t); else if (t < 22.4) s4(t); else if (t < 27.7) s5(t); else if (t < 37.9) s6(t); else if (t < 47.5) s7(t); else s8(t);
    c.restore();
  };
})();
