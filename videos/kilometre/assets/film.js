/* Le kilomètre fantôme, style « décor 3D + stickman habillé ».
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

  // ---------- les personnages ----------
  const COATS = [
    { f: "#3f7fc4", pat: "stripe", len: 150, w: 78 }, { f: "#8a4fa8", pat: "dot", len: 180, w: 88 },
    { f: RED, pat: "button", len: 164, w: 80 }, { f: "#f2b632", pat: "dot", len: 146, w: 82 },
    { f: "#3a3f5c", pat: "button", len: 182, w: 94 }, { f: "#8a4fa8", pat: "check", len: 168, w: 76 },
    { f: "#e58aa8", pat: "stripe", len: 150, w: 80 }, { f: "#2a9d9a", pat: "dot", len: 172, w: 84 },
    { f: "#c9ad86", pat: "button", len: 144, w: 84 }, { f: "#8c3a34", pat: "stripe", len: 162, w: 82 },
  ];
  const SHIRT = [["#dfe6ee", "plain"], ["#c8d3bd", "plain"], ["#2f7fd6", "run"], ["#e9d5c0", "plain"], ["#b9c4d6", "plain"], ["#e4dcea", "plain"], ["#d8e3e0", "plain"], ["#efe2c4", "plain"], ["#d9d3cc", "plain"], ["#cfdbe8", "plain"]];
  const LOOK = [
    { hair: "bun", hc: "#a4a8b8", gl: 1 }, { hair: "bald", hc: "#a9a7a5", mo: "#a9a7a5" }, { hair: "tuft", hc: "#5a2f1a" }, { hair: "curly", hc: "#e9b13c" }, { hair: "beanie", hc: "#2c3350", mo: "#3a2618" },
    { hair: "long", hc: "#a63c1e" }, { hair: "bob", hc: "#1f1b22" }, { hair: "bald", hc: "#6b4a30", mo: "#d9822b" }, { hair: "curly", hc: "#4a2c1c", gl: 1 }, { hair: "long", hc: "#e8c15a" },
  ];
  const SIZE = [0.84, 1.1, 1.02];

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
    const { x, y, s = 1, lean = 0, sq = 1, hop = 0, eyes = "dot", mouth = "smile", look = [0, 0], tilt = 0, coatOf = null, open = 0, seed = 1, who = 0, hat = 0, own = 1 } = p;
    const r = rig(p), lw = 7.6 * Math.pow(s, -0.25); shadow(p, r);
    c.save(); c.lineCap = c.lineJoin = "round"; c.translate(x, y - hop); c.scale(s / Math.sqrt(sq), s * sq);
    const br = 1 + Math.sin(T * 2.6 + seed * 1.9) * 0.008; c.scale(1, br); // respiration
    if (p.bird) { bird(p, r, lw); c.restore(); return; }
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
  function txt(s, x, y, size, col, halo = 0.22) { c.font = `800 ${size}px Montserrat`; c.textAlign = "center"; c.textBaseline = "middle"; c.lineJoin = "round"; if (halo) { c.strokeStyle = INK; c.lineWidth = size * halo; c.strokeText(s, x, y + 2); } c.fillStyle = col; c.fillText(s, x, y); }
  function cross(x, y, k, col, w) { if (k <= 0) return; c.lineCap = "round"; for (const [cc, ww] of [[INK, w * 1.9], [col, w]]) { poly([[x - 26 * k, y - 26 * k], [x + 26 * k, y + 26 * k]]); line(cc, ww); poly([[x + 26 * k, y - 26 * k], [x - 26 * k, y + 26 * k]]); line(cc, ww); } }
  const confetti = (n, t, y0, y1) => { const cs = ["#ffd25a", "#ff6b4a", "#4fb3e8", "#8fd16a", "#fff"]; for (let i = 0; i < n; i++) { const u = (hash(i) + t * (0.12 + hash(i + 3) * 0.12)) % 1; c.save(); c.translate(hash(i + 7) * W + Math.sin(t * 2 + i) * 24, lerp(y0, y1, u)); c.rotate(t * 3 + i); c.fillStyle = cs[i % 5]; c.fillRect(-8, -4 * Math.abs(Math.sin(t * 5 + i)) - 1, 16, 8 * Math.abs(Math.sin(t * 5 + i)) + 2); c.restore(); } };

  // ---------- instants de la voix (secondes) ----------
  const K = { poulet: 2.48, course: 3.47, min50: 4.68, traine: 7.24, chien: 7.96, pari: 9.24, km1: 11.48, pile: 13.32, verif: 13.71, km5: 14.68, km4: 16.25, km0: 17.72, jamais: 19.24, gagne: 20.65, sauf: 21.87, decale: 24.6, lent: 25.77, rapide: 26.57, entre: 27.51, pile5: 28.57, perdu: 30.01, double: 30.68, km3: 31.88, min15: 32.72, d3: 35.28, d2: 36.07, d1: 36.68, r1445: 37.32, partout: 38.76, pourquoi: 39.56, dix: 41.96, trois: 44.04, reste: 44.79, retard: 45.96, deux5: 47.48, toi: 49.64, fin: 53.7 };
  const CARTE = [[540,1235],[566,1231],[592,1228],[617,1224],[643,1220],[669,1217],[695,1213],[720,1209],[746,1204],[772,1200],[798,1195],[823,1190],[848,1184],[874,1178],[898,1170],[920,1156],[909,1136],[885,1126],[860,1119],[835,1112],[809,1107],[784,1102],[758,1097],[732,1093],[707,1089],[681,1085],[655,1081],[630,1077],[604,1073],[578,1069],[552,1065],[526,1062],[501,1058],[475,1054],[449,1050],[423,1046],[398,1042],[372,1038],[346,1033],[321,1029],[295,1024],[270,1018],[244,1012],[219,1005],[195,996],[178,978],[197,961],[221,952],[246,945],[272,938],[297,933],[323,928],[348,923],[374,919],[400,914],[425,910],[451,906],[477,902],[502,898],[528,894],[554,890],[580,886],[605,882],[631,878],[657,874],[683,869],[708,865],[734,860],[759,855],[785,849],[810,843],[835,836],[860,827],[881,812],[869,792],[845,782],[820,774],[795,768],[770,762],[744,756],[719,751],[693,747],[667,742],[642,738],[616,733],[590,729],[565,725],[539,720],[513,716],[488,712],[462,708],[436,703],[410,699],[385,694],[359,689],[334,684],[308,678],[283,671],[258,664],[234,654],[218,635]]; // tracé écrit par decors.py

  // ---------- la course : temps de passage exact (minutes) au kilomètre s ----------
  const CC = 10 / 9, passage = (s) => 5 * s + CC * (Math.sin((PI * s) / 3) ** 2 - 0.075 * s);
  const chrono = (s, L) => passage(s + L) - passage(s); // 10 km = 50:00 ; 3 km = 14:45 partout
  const PILE = 0.9586; // départ du kilomètre couru en 5:00
  const mn = (m) => { const q = Math.round(m * 60); return Math.floor(q / 60) + ":" + String(q % 60).padStart(2, "0"); };

  // ---------- personnages ----------
  const leo = (o) => man({ who: 2, own: 1.02, seed: 3, bib: 1, ...o });
  const mamie = (o) => man({ who: 0, own: 1.1, seed: 1, coatOf: 1, ...o });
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

  // ---------- afficheurs ----------
  function carton(x, y, k, haut, val, col = "#fff", w = 470) { // chronomètre
    if (k <= 0) return; c.save(); c.translate(x, y); c.scale(k, k); c.beginPath(); c.roundRect(-w / 2, -118, w, 236, 40); c.fillStyle = "rgba(10,6,24,0.35)"; c.save(); c.translate(0, 14); c.fill(); c.restore();
    const g = c.createLinearGradient(0, -118, 0, 118); g.addColorStop(0, "#2d3563"); g.addColorStop(1, "#141a3a"); c.fillStyle = g; c.fill(); line(INK, 20); line("#ffc93d", 8);
    txt(haut, 0, -66, 48, "#fff", 0); txt(val, 0, 34, 138, col, 0.14); c.restore();
  }
  const CP = (s) => { const f = cl(s / 10) * (CARTE.length - 1), i = Math.min(CARTE.length - 2, Math.floor(f)), k = f - i, a = CARTE[i], b = CARTE[i + 1]; return [-12 + lerp(a[0], b[0], k) * (1104 / 1080), -21 + lerp(a[1], b[1], k) * (1962 / 1920), 1 - 0.34 * cl(s / 10)]; };
  const trait = (a, b) => { c.beginPath(); for (let i = 0; i <= 40; i++) { const p = CP(lerp(a, b, i / 40)); i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); } };
  function fenetre(a, L, col, k = 1) { const z = CP(a + L / 2)[2]; c.lineCap = "butt"; c.lineJoin = "round"; c.save(); c.globalAlpha = k; trait(a, a + L); line(INK, 74 * z); trait(a, a + L); line(col, 52 * z); c.setLineDash([22, 20]); trait(a, a + L); line("rgba(255,255,255,0.75)", 7); c.restore();
    for (const q of [a, a + L]) { const p = CP(q); c.lineCap = "round"; poly([[p[0], p[1] + 6], [p[0], p[1] - 104 * p[2]]]); line(INK, 19); poly([[p[0], p[1] + 6], [p[0], p[1] - 104 * p[2]]]); line("#fff", 8); poly([[p[0], p[1] - 104 * p[2]], [p[0] + 62 * p[2], p[1] - 82 * p[2]], [p[0], p[1] - 58 * p[2]]], true); c.fillStyle = col; c.fill(); c.lineJoin = "round"; line(INK, 7); } }
  function bornes(k = 1) { for (let i = 0; i <= 10; i++) { const p = CP(i), q = 25 * p[2] * back(cl(k * 2 - i * 0.1)); if (q < 1) continue; c.beginPath(); c.arc(p[0], p[1], q, 0, 7); c.fillStyle = "#fff"; c.fill(); line(INK, 6); if (q > 12) { c.font = `800 ${Math.round(q * 1.15)}px Montserrat`; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = INK; c.fillText(i, p[0], p[1] + 2); } } }

  // ---------- plans (instants de la voix) ----------
  const ROUGE = "#ff5a3c", BLEU = "#3fa9f5", OK = "#ffc93d", VERT = "#7ed957";
  const AR = [0.5, -0.12, 0.34];
  function duo(t, l, m, z = 1) { mamie({ x: 330, y: 1640, s: 1.72 * z, sun: AR, ...m }); (l.bird ? man : leo)({ x: 755, y: 1650, s: 1.86 * z, who: 2, own: 1.02, seed: 3, sun: AR, ...l }); }
  function a0(t) { // l'enjeu : finir en poulet
    const u = t - K.poulet, b = Math.sin(t * 8); stage("bg-arrivee", 1.03 + t * 0.02 + (u > 0 ? 0.05 * out(cl(u / 0.3)) : 0), 600, 1200, u > 0 && u < 0.3 ? 16 : 0);
    duo(t, u < 0.05 ? { eyes: "wide", mouth: "wavy", look: [-1, 0.1], aL: [0.8, 0.5 + b * 0.05], aR: [0.8, 0.5 - b * 0.05], tilt: b * 0.03 } : { bird: 1, eyes: "wide", mouth: "jaw", look: [0, 0.6], sq: 1 + kick(u, 0.2), aL: [1.5, 1.9 + Math.sin(t * 22) * 0.35], aR: [1.5, 1.9 + Math.sin(t * 22) * 0.35] },
      { eyes: u > 0 ? "happy" : "dot", mouth: "grin", look: [1, 0], hop: u > 0 ? Math.abs(Math.sin(t * 9)) * 24 : 0, aL: [0.8, 0.9], aR: t < K.poulet - 1.2 ? [0.7, 0.9] : [1.45, 1.75 + b * 0.12], tilt: 0.05 });
    if (u < 0) sweat(800, 990, t); pouf(u, 755, 1370, 1.1); if (u > 0) plumes(26, u, 755, 1300);
  }
  const X0 = (t) => 760 * (Math.min(t, K.traine) - K.course) + 230 * cl(t - K.traine, 0, K.chien - K.traine) + 900 * Math.max(0, t - K.chien);
  function a1(t) { // la course, vue de côté
    const im = IMG("bg-parcours"), L = im.naturalWidth * (H / im.naturalHeight), x = Math.min(L - W - 10, 60 + X0(t) * 0.62), slow = t > K.traine && t < K.chien, dog = t - K.chien, w = X0(t) / 46;
    const sh = slow ? 0 : 5; c.drawImage(im, -x, Math.sin(t * 24) * sh * 0.5 - 6, L, H + 12);
    if (!slow) { c.lineCap = "round"; for (let i = 0; i < 9; i++) { const y = 1080 + hash(i) * 560, q = W - ((t * 2300 + hash(i + 5) * 1900) % 1900); c.globalAlpha = 0.6; poly([[q, y], [q + 220, y]]); line("#fff", 7); } c.globalAlpha = 1; }
    const px = lerp(620, dog > 0 ? 730 : 560, dog > 0 ? io(cl(dog / 0.5)) : io(seg(t, K.traine, K.traine + 0.4)));
    if (dog > -0.1) chien(lerp(-330, 235, out(cl((dog + 0.1) / 0.7))) + Math.sin(t * 5) * 22, 1712, 1.32, t * 17);
    leo({ x: px, y: 1700, s: 1.8, sun: [0.5, -0.12, 0.34], lean: slow ? 0.1 : 0.3, walk: w * (slow ? 1.4 : 1), hop: slow ? 0 : Math.abs(Math.sin(w)) * 26, eyes: slow ? "shut" : dog > 0 ? "wide" : "dot", mouth: slow ? "wavy" : dog > 0 ? "jaw" : "grin", look: dog > 0 ? [-1, 0.2] : [1, 0], tilt: slow ? 0.16 + Math.sin(t * 4) * 0.06 : 0,
      aL: slow ? [0.15, 0.05] : [1.1 + Math.sin(w) * 0.9, 1.9 + Math.sin(w) * 0.7], aR: slow ? [0.15, 0.05] : dog > 0 ? [2.1, 2.7 + Math.sin(t * 24) * 0.3] : [1.1 - Math.sin(w) * 0.9, 1.9 - Math.sin(w) * 0.7] });
    if (slow || dog > 0) sweat(px + 30, 1080, t);
    const k = back(seg(t, K.course + 0.5, K.course + 0.8)); if (k > 0) { carton(330, 420, k * 0.86, "distance", "10 km", "#fff"); carton(750, 420, back(seg(t, K.min50, K.min50 + 0.3)) * 0.86, "temps", "50:00", OK); }
  }
  function a2(t) { // le pari de Mamie
    const b = Math.sin(t * 8), p = t - K.pile; stage("bg-arrivee", 1.04 + seg(t, K.pari, K.verif) * 0.05, 400, 1250, p > 0 && p < 0.25 ? 14 : 0);
    duo(t, { eyes: p > 0 ? "wide" : "dot", mouth: p > 0 ? "wavy" : "flat", look: [-1, -0.4], aL: [0.5, 1.2], aR: [0.5, 1.2], tilt: 0.05 }, { eyes: p > 0 ? "happy" : "dot", mouth: "grin", look: [0.7, -0.7], sq: 1 + kick(p, 0.12), aL: [0.8, 1.0], aR: [2.2, 2.7 + b * 0.12], tilt: -0.05 }, 0.93);
    const k = back(seg(t, K.km1, K.km1 + 0.3)); carton(540, 800, k * (1 + kick(p, 0.3)), "1 km", p > 0 ? "5:00" : "?", OK);
  }
  const KM = ["km5", "km4", "km0"];
  function bas(t, l, m) { mamie({ x: 330, y: 1862, s: 0.93, sun: AR, ...m }); (l.bird ? man : leo)({ x: 750, y: 1862, s: 0.99, who: 2, own: 1.02, seed: 3, sun: AR, ...l }); }
  function a3(t) { // on vérifie de borne en borne
    const n = t < K.km5 ? -1 : t < K.km4 ? 0 : t < K.km0 ? 1 : t < K.jamais ? 2 : 3, win = t - K.gagne, b = Math.sin(t * 9); stage("bg-carte", 1.0 + seg(t, K.verif, K.sauf) * 0.03, 540, 950);
    if (n >= 0 && n < 3) { const at = K[KM[n]], u = t - at; for (let i = 0; i < n; i++) fenetre(i, 1, "#8b93b8"); fenetre(n, lerp(0.02, 1, out(cl(u / 0.3))), n === 0 ? ROUGE : BLEU); }
    if (n === 3) { const q = cl((t - K.jamais) / 0.7) * 10; for (let i = 0; i < 10; i++) if (q > i) fenetre(i, 1, chrono(i, 1) > 5 ? ROUGE : BLEU); }
    bornes(seg(t, K.verif, K.verif + 0.7));
    if (n < 0) carton(540, 330, back(seg(t, K.verif, K.verif + 0.3)), "on cherche", "5:00", OK); else if (n < 3) { const u = t - K[KM[n]]; carton(540, 330, 1 + kick(u, 0.2), "du km " + n + " au km " + (n + 1), mn(chrono(n, 1)), n === 0 ? "#ff8a70" : "#8fd0ff"); } else carton(540, 330, 1 + kick(t - K.jamais, 0.2), "5:00", "jamais !", "#ff8a70", 720);
    bas(t, win > 0 ? { eyes: "happy", mouth: "grin", hop: Math.abs(Math.sin(t * 10)) * 60, aL: [2.4, 2.8 + b * 0.2], aR: [2.4, 2.8 - b * 0.2] } : { eyes: "wide", mouth: n < 0 ? "wavy" : "smile", look: [-0.3, -1], aL: [0.6, 1.4], aR: [0.6, 1.4] }, win > 0 ? { eyes: "dot", mouth: "smile", look: [0.6, -0.4], aL: [0.6, 1.2], aR: [0.6, 1.2], tilt: 0.08 } : { eyes: "wide", mouth: "flat", look: [0.3, -1], aL: [0.7, 1.1], aR: [0.7, 1.1] });
    if (win > 0) confetti(50, t, 200, 1900);
  }
  const depart = (t) => { if (t < K.decale) return 0.07 * Math.sin((t - K.sauf) * 5) ** 2; if (t < K.lent + 0.5) return 0.02; if (t < K.entre) return lerp(0.02, 2, io(seg(t, K.lent + 0.5, K.rapide + 0.25))); return lerp(2, PILE, io(seg(t, K.entre, K.pile5))); };
  function a4(t) { // la fenêtre glisse : de trop lent à trop rapide, elle passe par 5:00
    const s = depart(t), m = chrono(s, 1), u = t - K.pile5, ok = u >= 0, col = ok ? OK : m > 5 ? ROUGE : BLEU, z = 1.03 + 0.2 * io(seg(t, K.sauf, K.sauf + 0.8)) * (1 - io(seg(t, K.pile5 + 0.05, K.pile5 + 0.4)) * 0.4);
    c.save(); stage("bg-carte", z, 900, 1290, ok && u < 0.25 ? 14 : 0); bornes(1); fenetre(s, 1, col); if (ok) { c.save(); c.globalAlpha = cl(1 - u / 0.6); trait(s, s + 1); line("#fff", 60 + u * 200); c.restore(); } c.restore();
    carton(540, 330, 1 + kick(u, 0.3) + (t < K.decale ? 0 : 0), ok ? "PILE !" : t < K.lent || t > K.entre ? "1 km" : m > 5 ? "trop lent" : "trop rapide", ok ? "5:00" : m < 5 ? mn(Math.floor(m * 60 + 1e-6) / 60) : mn(m), ok ? OK : m > 5 ? "#ff8a70" : "#8fd0ff");
    bas(t, { eyes: "wide", mouth: ok ? "jaw" : t > K.rapide ? "wavy" : "o", look: [-0.4, -1], aL: ok ? [2.3, 2.6] : [0.6, 1.2], aR: ok ? [2.3, 2.6] : [0.6, 1.2] }, { eyes: ok ? "happy" : "dot", mouth: "grin", look: [0.4, -1], hop: ok ? Math.abs(Math.sin(t * 10)) * 50 : 0, aL: [0.7, 1], aR: [2.1, 2.6 + Math.sin(t * 9) * 0.15] });
  }
  function a5(t) { // perdu : gros plan sur le poulet
    const u = t - K.perdu, b = Math.sin(t * 9); stage("bg-arrivee", 1.3 + u * 0.05, 740, 1330, u < 0.3 ? 18 : 0);
    duo(t, u < 0.06 ? { eyes: "wide", mouth: "jaw" } : { bird: 1, eyes: "dot", mouth: "flat", look: [0, 0], sq: 1 + kick(u, 0.22), aL: [0.5, 0.3], aR: [0.5, 0.3] }, { eyes: "happy", mouth: "grin", hop: Math.abs(b) * 34, aL: [2.2, 2.7], aR: [2.2, 2.7 + b * 0.2], tilt: b * 0.06 }); pouf(u, 755, 1370, 1.1); plumes(30, u, 755, 1300);
  }
  function a6(t) { // stade : Mamie double la mise
    const rev = t - K.r1445, n = t < K.d3 ? 0 : t < K.d2 ? 3 : t < K.d1 ? 2 : 1, cnt = n && rev < 0, u = n ? t - K["d" + n] : 0, b = Math.sin(t * 8), km = t > K.km3; stage("bg-stade", 1.03 + seg(t, K.double, K.r1445) * 0.07, 540, 1000, rev > 0 && rev < 0.3 ? 18 : 0);
    const y = 725; if (rev > 0) { txt("3 km", 540, y - 125, 84, "#fff", 0.16); c.save(); c.translate(540, y + 45); c.scale(1 + kick(rev, 0.3), 1 + kick(rev, 0.3)); txt("14:45", 0, 0, 186, ROUGE, 0.14); c.restore(); }
    else if (cnt) { c.save(); c.translate(540, y); const z = 1.6 - 0.6 * out(cl(u / 0.25)); c.scale(z, z); txt(n, 0, 0, 330, OK, 0.1); c.restore(); }
    else { const k = back(seg(t, K.km3, K.km3 + 0.3)), q = back(seg(t, K.min15, K.min15 + 0.3)); if (k > 0) { c.save(); c.translate(540, y - 125); c.scale(k, k); txt("3 km", 0, 0, 110, "#fff", 0.16); c.restore(); } if (q > 0) { c.save(); c.translate(540, y + 50); c.scale(q, q); txt("15:00 ?", 0, 0, 140, OK, 0.14); c.restore(); } if (!km) txt("× 2", 540, y, 240 * (1 + kick(t - K.double - 0.5, 0.3)), OK, 0.12); }
    tinted("#6f7dff", 0.09, () => duo(t, { bird: 1, y: 1660, eyes: rev > 0 ? "happy" : "wide", mouth: rev > 0 ? "grin" : cnt ? "wavy" : "o", look: rev > 0 ? [0, -0.5] : cnt ? [-0.3, -1] : [-1, 0], hop: rev > 0 ? Math.abs(Math.sin(t * 10)) * 50 : 0, aL: rev > 0 ? [2.2, 2.6] : [0.6, 0.4 + b * 0.08], aR: rev > 0 ? [2.2, 2.6] : [0.6, 0.4 - b * 0.08] }, { eyes: rev > 0 ? "wide" : cnt ? "wide" : "dot", mouth: rev > 0 ? "jaw" : "grin", look: rev > 0 || cnt ? [0.3, -1] : [0.8, 0], sq: 1 + kick(t - K.double, 0.12), aL: [0.8, 1.1], aR: rev > 0 ? [0.5, 0.3] : [1.6, 2.4 + b * 0.15] }, 0.94));
  }
  function a7(t) { // partout : la fenêtre de 3 km balaie tout le parcours
    const u = t - K.partout, s = 7 * io(seg(t, K.partout + 0.05, K.pourquoi + 0.6)); stage("bg-carte", 1.02, 540, 950); fenetre(s, 3, ROUGE); bornes(1); carton(540, 330, 1 + kick(u, 0.2), "3 km, partout", mn(chrono(s, 3)), "#ff8a70", 520);
    bas(t, { bird: 1, eyes: "happy", mouth: "grin", hop: Math.abs(Math.sin(t * 10)) * 40, aL: [2.2, 2.6], aR: [2.2, 2.6] }, { eyes: "wide", mouth: "jaw", look: [0.4, -1], aL: [2.3, 2.5], aR: [2.3, 2.5] });
  }
  function bloc(x, y, w, h, col, s, z = 46) { if (w < 4) return; c.beginPath(); c.roundRect(x + 4, y, w - 8, h, 12); c.fillStyle = col; c.fill(); line(INK, 7); c.save(); c.clip(); c.fillStyle = "rgba(255,255,255,0.28)"; c.fillRect(x, y, w, h * 0.22); c.restore(); if (s && w > 40) txt(s, x + w / 2, y + h / 2 + 2, z, "#fff", 0.2); }
  function a8(t) { // en classe : 10 tient, 3 laisse un reste
    const b = Math.sin(t * 7), X = 180, U = 72, c1 = t - K.dix, c3 = t - K.trois, r = t - K.reste, f = t - K.retard; stage("bg-classe", 1.02 + seg(t, K.pourquoi, K.deux5) * 0.04, 540, 900);
    if (c1 < 0) { txt("1 km", 345, 640, 92, "#fff", 0.12); txt("3 km", 735, 640, 92, "#fff", 0.12); const k = back(seg(t, K.pourquoi + 1.05, K.pourquoi + 1.35)), q = back(seg(t, K.pourquoi + 1.6, K.pourquoi + 1.9)); if (k > 0) { c.lineCap = c.lineJoin = "round"; for (const [cc, w] of [[INK, 44], [VERT, 24]]) { poly([[345 - 58 * k, 800], [345 - 14 * k, 800 + 46 * k], [345 + 66 * k, 800 - 52 * k]]); line(cc, w); } } cross(735, 800, q * 2, ROUGE, 24); }
    else { for (let i = 0; i < 10; i++) { const k = back(seg(c1, 0.1 + i * 0.09, 0.3 + i * 0.09)); if (k > 0) { c.save(); c.translate(X + i * U + U / 2, 600); c.scale(k, k); bloc(-U / 2, -52, U, 104, OK, "1", 44); c.restore(); } }
      if (c1 > 1.2) { const k = back(seg(c1, 1.2, 1.45)); c.lineCap = c.lineJoin = "round"; if (c3 < 0) for (const [cc, w] of [[INK, 40], [VERT, 22]]) { poly([[540 - 58 * k, 790], [540 - 14 * k, 790 + 46 * k], [540 + 66 * k, 790 - 52 * k]]); line(cc, w); } }
      if (c3 > 0) for (let i = 0; i < 3; i++) { const k = back(seg(c3, 0.05 + i * 0.16, 0.3 + i * 0.16)); if (k > 0) { c.save(); c.translate(X + i * 3 * U + 1.5 * U, 760); c.scale(k, k); bloc(-1.5 * U, -52, 3 * U, 104, BLEU, "3", 56); c.restore(); if (f > 0) txt("14:45", X + (i * 3 + 1.5) * U, 862, 44, "#8fd0ff", 0.16); } }
      if (r > 0) { const k = back(seg(r, 0, 0.3)), sh = f > 0 ? Math.sin(t * 40) * 5 * Math.exp(-f * 1.2) : 0; c.save(); c.translate(X + 9.5 * U + sh, 760); c.scale(k * (1 + kick(f, 0.5)), k * (1 + kick(f, 0.5))); bloc(-U / 2, -52, U, 104, ROUGE, f > 0 ? "" : "1", 44); if (f > 0) { c.save(); c.scale(0.8, 0.8); c.translate(0, -6); face("wide", "wavy", [-0.6, 0.3], 9, null); c.restore(); } c.restore(); if (f > 0) { const q = back(seg(f, 0.1, 0.35)); c.save(); c.translate(X + 9.3 * U, 922); c.scale(q, q); txt("5:45", 0, 0, 66, "#ff8a70", 0.18); c.restore(); } } }
    tinted("#ffb45a", 0.08, () => { man({ bird: 1, who: 2, own: 1.02, seed: 3, x: 790, y: 1645, s: 1.62, sun: AR, eyes: f > 0 ? "wide" : "dot", mouth: f > 0 ? "o" : "smile", look: [-0.6, -0.9], aL: [2.0, 2.6 + b * 0.12], aR: [0.6, 0.6], tilt: -0.05 }); mamie({ x: 300, y: 1622, s: 1.5, sun: AR, eyes: c1 < 0 ? "wide" : f > 0 ? "wide" : "dot", mouth: c1 < 0 ? "wavy" : f > 0 ? "o" : "smile", look: [0.5, -1], aL: [0.7, 0.8], aR: c1 < 0 ? [0.7, 2.6 + b * 0.1] : [0.7, 1.1], tilt: c1 < 0 ? 0.12 : 0 }); });
  }
  function a9(t) { // le soir : la dernière question reste ouverte, tout le monde en poulet
    const u = t - K.deux5, g = t - K.toi, b = Math.sin(t * 8), hop = (q) => (g > 0 ? Math.abs(Math.sin(t * 7 + q)) * 34 : 0); stage("bg-soir", 1.03 + seg(t, K.deux5, K.fin) * 0.05, 540, 1100);
    const m = t - K.deux5 - 0.55; carton(540, 520, back(seg(t, K.deux5 + 0.1, K.deux5 + 0.4)) * (1 - out(seg(t, K.toi - 0.15, K.toi))), "2,5 km", "12:30 ?", OK, 640);
    tinted("#ff9a5a", 0.12, () => { const o = { eyes: g > 0 ? "happy" : "dot", mouth: g > 0 ? "grin" : "smile", look: [0.2, -0.9] };
      if (m < 0) mamie({ x: 320, y: 1625, s: 1.6, sun: AR, eyes: "wide", mouth: "wavy", look: [1, 0] }); else man({ bird: 1, who: 0, own: 1.1, seed: 1, x: 320, y: 1605, s: 1.5, sun: AR, ...o, hop: hop(1), sq: 1 + kick(m, 0.2), aL: [1.2, 1.7 + b * 0.3], aR: g > 0 ? [2.1, 2.6 + b * 0.15] : [1.2, 1.7 + b * 0.3], ...(g > 0 ? {} : { eyes: "wide", mouth: "o", look: [0, 0.5] }) });
      man({ bird: 1, who: 2, own: 1.02, seed: 3, x: 760, y: 1660, s: 1.68, sun: AR, ...o, hop: hop(0), aL: g > 0 ? [2.1, 2.6 - b * 0.15] : [0.8, 0.9], aR: [1.0, 1.4 - b * 0.3] }); });
    if (m > 0) { pouf(m, 320, 1400, 1); plumes(20, m, 320, 1330); }
  }
  window.CUES = K;
  window.drawFilm = (t) => {
    T = t; c = main; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.imageSmoothingQuality = "high"; c.fillStyle = "#0b0a12"; c.fillRect(0, 0, W, H); c.save();
    const S = [[K.course, a0], [K.pari, a1], [K.verif, a2], [K.sauf, a3], [K.perdu, a4], [K.double + 0.5, a5], [K.partout, a6], [K.pourquoi + 0.7, a7], [K.deux5, a8], [K.fin, a9]];
    (S.find((s) => t < s[0]) || [0, (q) => a0(0)])[1](t); c.restore();
  };
})();
