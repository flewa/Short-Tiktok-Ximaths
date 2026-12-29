/* Le vestiaire : tout le dessin est une fonction pure du temps t (secondes). */
(() => {
  const cv = document.getElementById("world"), c = cv.getContext("2d");
  const W = 1080, H = 1920, BG = "#111110", LIT = "#1f1d1a", INK = "#fff8ec", CORAL = "#ff8062";
  const PI = Math.PI;
  // ---------- outils ----------
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const seg = (t, a, b) => cl((t - a) / (b - a));
  const lerp = (a, b, k) => a + (b - a) * k;
  const io = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const out = (k) => 1 - Math.pow(1 - k, 4);
  const back = (k) => 1 + 2.4 * Math.pow(k - 1, 3) + 1.4 * Math.pow(k - 1, 2);
  const spring = (t, f = 2.2, d = 5) => (t <= 0 ? 0 : 1 - Math.exp(-d * t) * Math.cos(2 * PI * f * t));
  const hash = (n) => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
  let T = 0, jAmp = 1.6;
  const J = (seed) => (hash(seed + Math.floor(T * 8) * 13.37) - 0.5) * 2 * jAmp; // trait qui « bout »
  const stroke = (col, w) => { c.strokeStyle = col; c.lineWidth = w; c.stroke(); };
  const poly = (p, close) => { c.beginPath(); p.forEach((q, i) => (i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); if (close) c.closePath(); };
  c.lineCap = c.lineJoin = "round";

  // ---------- manteaux : un style par invité ----------
  const COATS = [
    { f: "#6f6b62", pat: "stripe", len: 118, w: 1.0 }, { f: "#3c3934", pat: "check", len: 150, w: 1.15 },
    { f: CORAL, pat: "button", len: 138, w: 1.05 }, { f: "#a8a294", pat: "dot", len: 108, w: 1.1 },
    { f: "#4d4a43", pat: "button", len: 152, w: 1.2 }, { f: "#8b8578", pat: "check", len: 140, w: 0.95 },
    { f: "#d8d1c1", pat: "stripe", len: 122, w: 1.0 }, { f: "#56524a", pat: "dot", len: 146, w: 1.05 },
    { f: "#bdb6a6", pat: "button", len: 104, w: 1.15 }, { f: "#767166", pat: "stripe", len: 134, w: 1.1 },
  ];
  const SIZE = [0.8, 1.22, 1.05, 0.72, 1.32, 1.12, 0.9, 1.08, 0.75, 1.0];
  const WEARS = [4, 8, 3, 5, 2, 0, 9, 6, 7, 1]; // un vrai dérangement : personne n'a le sien
  const COLX = [120, 330, 540, 750, 960];
  const POS = SIZE.map((_, i) => (i < 5 ? [COLX[i], 1580] : [COLX[i - 5], 1327]));

  function along(pts, L) { // point à la distance L sur le bras ; au-delà, la manche pend
    let p = pts[0], res = [p];
    for (let i = 1; i < pts.length; i++) {
      const d = Math.hypot(pts[i][0] - p[0], pts[i][1] - p[1]);
      if (L <= d) { res.push([lerp(p[0], pts[i][0], L / d), lerp(p[1], pts[i][1], L / d)]); return res; }
      L -= d; p = pts[i]; res.push(p);
    }
    res.push([p[0], p[1] + L]); return res;
  }
  function coat(n, aL, aR, st, k, floor, lw, open = 0, seed = 0) {
    const sh = 31 * k, hem = 54 * k * st.w, top = n[1] + 4, bot = Math.min(top + st.len * k, floor - 3);
    const spread = top + st.len * k > floor ? 1.25 : 1;
    for (const a of [aL, aR]) {
      const s = along(a, 100 * k);
      poly(s); stroke(INK, 27 * k + lw * 1.5); poly(s); stroke(st.f, 27 * k);
    }
    const j = (i) => J(seed * 31 + i);
    if (open < 0.02) {
      const b = [[n[0] - sh + j(1), top], [n[0] + sh + j(2), top], [n[0] + hem * spread + j(3), bot + j(4)], [n[0] - hem * spread + j(5), bot + j(6)]];
      poly(b, true); c.fillStyle = st.f; c.fill();
      c.save(); poly(b, true); c.clip(); pattern(n, st, k, top, bot, hem * spread); c.restore();
      poly(b, true); stroke(INK, lw);
      poly([[n[0], top], [n[0] + j(7), bot]]); stroke(INK, lw * 0.6);
      poly([[n[0] - 15 * k, top], [n[0], top + 24 * k], [n[0] + 15 * k, top]]); stroke(INK, lw * 0.7);
    } else {
      for (const [sd, a] of [[-1, aL], [1, aR]]) {
        const h = a[2], o = open;
        const b = [[n[0] + sd * 6, top], [n[0] + sd * sh, top], [lerp(n[0] + sd * hem, h[0], o), lerp(top + 40, h[1], o)],
          [lerp(n[0] + sd * hem, h[0] + sd * 6, o), bot + j(8 + sd)], [n[0] + sd * lerp(2, 34, o), bot]];
        poly(b, true); c.fillStyle = "#c9553b"; c.fill(); stroke(INK, lw);
      }
    }
  }
  function pattern(n, st, k, top, bot, hem) {
    const pale = ["#d8d1c1", "#bdb6a6", "#a8a294", CORAL].includes(st.f), col = pale ? "#2a2824" : INK;
    c.globalAlpha = 0.55; c.fillStyle = col;
    if (st.pat === "stripe") for (let y = top + 34 * k; y < bot; y += 30 * k) c.fillRect(n[0] - hem, y, hem * 2, 7 * k);
    if (st.pat === "dot") for (let y = top + 28 * k, r = 0; y < bot; y += 24 * k, r++) for (let x = -3; x <= 3; x++) { c.beginPath(); c.arc(n[0] + (x + (r % 2) / 2) * 24 * k, y, 4.5 * k, 0, 7); c.fill(); }
    if (st.pat === "check") { for (let y = top + 26 * k; y < bot; y += 34 * k) c.fillRect(n[0] - hem, y, hem * 2, 4 * k); for (let x = -3; x <= 3; x++) c.fillRect(n[0] + x * 27 * k + 11 * k, top, 4 * k, bot - top); }
    c.globalAlpha = 1;
    if (st.pat === "button") for (let y = top + 44 * k; y < bot - 14 * k; y += 30 * k) { c.beginPath(); c.arc(n[0] + 13 * k, y, 5 * k, 0, 7); c.fillStyle = col; c.fill(); }
  }

  // ---------- le stickman ----------
  function man(p) {
    const { x, y, s = 1, lean = 0, sq = 1, hop = 0, aL = [0.35, 0.2], aR = [0.35, 0.2], st = 26, walk = 0,
      eyes = "dot", mouth = "smile", look = [0, 0], tilt = 0, coatOf = null, open = 0, hat = 0, tuft = 0, seed = 1, dark = false, ground = BG } = p;
    c.save(); c.translate(x, y - hop); c.scale(s / Math.sqrt(sq), s * sq);
    const lw = 9 / Math.pow(s, 0.45), j = (i) => J(seed * 97 + i);
    const n = [lean * 90, -205], hd = [lean * 125 + j(1), -246 + j(2)], sh = [n[0], -192];
    const arm = (a, sd) => { const e = [sh[0] + sd * Math.sin(a[0]) * 58, sh[1] + Math.cos(a[0]) * 58]; return [sh, e, [e[0] + sd * Math.sin(a[1]) * 58 + j(3 + sd), e[1] + Math.cos(a[1]) * 58]]; };
    if (!dark) {
      const hip = [0, -112];
      for (const sd of [-1, 1]) {
        const ph = walk ? Math.sin(walk + (sd > 0 ? PI : 0)) : 0, fx = sd * st + ph * 34, fy = walk ? -Math.max(0, Math.cos(walk + (sd > 0 ? PI : 0))) * 26 : 0;
        c.beginPath(); c.moveTo(...hip); c.quadraticCurveTo(sd * (st * 0.7) + j(5 + sd), -58, fx, fy); c.lineTo(fx + sd * 13, fy); stroke(INK, lw);
      }
      poly([hip, n]); stroke(INK, lw);
      const L = arm(aL, -1), R = arm(aR, 1);
      poly(L); stroke(INK, lw); poly(R); stroke(INK, lw);
      if (coatOf !== null) coat(n, L, R, COATS[coatOf], SIZE[coatOf] / (p.own || s), 0, lw, open, seed);
      if (coatOf === null || (100 * SIZE[coatOf]) / (p.own || s) < 112) for (const h of [L[2], R[2]]) { c.beginPath(); c.arc(h[0], h[1], lw * 0.85, 0, 7); c.fillStyle = INK; c.fill(); }
    }
    c.translate(hd[0], hd[1]); c.rotate(tilt + lean * 0.25);
    if (!dark) {
      c.beginPath(); c.ellipse(0, 0, 40 + j(8) * 0.6, 40 + j(9) * 0.6, 0, 0, 7); c.fillStyle = ground; c.fill(); stroke(INK, lw);
      if (tuft) for (const [a, b] of [[-10, -16], [0, -2], [9, 14]]) { c.beginPath(); c.moveTo(a * 0.6, -39); c.quadraticCurveTo(a, -54, b, -64 + Math.abs(b) * 0.4); stroke(INK, lw * 0.75); }
      if (hat) { poly([[-22, -36], [2, -88 + j(10)], [22, -36]], true); c.fillStyle = "#57534a"; c.fill(); stroke(INK, lw * 0.75); c.beginPath(); c.arc(2, -90, 7, 0, 7); c.fillStyle = INK; c.fill(); }
    }
    face(eyes, mouth, look, lw, dark, seed, ground);
    c.restore();
  }
  function face(eyes, mouth, look, lw, dark, seed, ground) {
    const lx = look[0] * 9, ly = look[1] * 7;
    const blink = (T + seed * 0.73) % 2.7 < 0.1;
    for (const sd of [-1, 1]) {
      const ex = sd * 15 + lx, ey = -5 + ly;
      c.beginPath();
      if (blink || eyes === "shut") { c.moveTo(ex - 8, ey); c.lineTo(ex + 8, ey); stroke(INK, lw * 0.6); }
      else if (eyes === "happy") { c.arc(ex, ey + 4, 8, PI * 1.1, PI * 1.9); stroke(INK, lw * 0.65); }
      else if (eyes === "wide") {
        const big = dark ? 1.25 : 1;
        c.ellipse(ex, ey, 11 * big, 14 * big, 0, 0, 7); c.fillStyle = INK; c.fill();
        c.beginPath(); c.arc(ex + look[0] * 5, ey + look[1] * 6, 4.6 * big, 0, 7); c.fillStyle = "#111110"; c.fill();
      } else { c.arc(ex, ey, 5.4, 0, 7); c.fillStyle = INK; c.fill(); }
    }
    if (dark) return;
    c.beginPath(); const mx = lx * 0.8, my = 14 + ly * 0.7;
    if (mouth === "smile") { c.arc(mx, my - 6, 13, 0.25, PI - 0.25); stroke(INK, lw * 0.6); }
    else if (mouth === "flat") { c.moveTo(mx - 10, my + 3); c.lineTo(mx + 10, my + 3); stroke(INK, lw * 0.6); }
    else if (mouth === "wavy") { c.moveTo(mx - 13, my + 3); c.quadraticCurveTo(mx - 7, my - 5, mx, my + 3); c.quadraticCurveTo(mx + 7, my + 11, mx + 13, my + 3); stroke(INK, lw * 0.6); }
    else if (mouth === "o") { c.ellipse(mx, my + 4, 6, 8, 0, 0, 7); c.fillStyle = INK; c.fill(); }
    else if (mouth === "grin") { c.arc(mx, my - 5, 16, 0.1, PI - 0.1); c.closePath(); c.fillStyle = INK; c.fill(); }
    else if (mouth === "jaw") { c.ellipse(mx, my + 13, 12, 20, 0, 0, 7); c.fillStyle = ground; c.fill(); stroke(INK, lw * 0.7); }
  }

  // ---------- décor de la fête ----------
  const HOOKS = [5, 8, 0, 6, 2, 9, 3, 7, 1, 4];
  function party(dim) {
    c.save(); c.globalAlpha = dim;
    c.beginPath(); c.moveTo(-20, 612); c.quadraticCurveTo(270, 690, 540, 616); c.quadraticCurveTo(810, 690, 1100, 612); stroke("#8b8578", 5);
    for (let i = 0; i < 10; i++) {
      const u = ((i % 5) + 0.5) / 5, x0 = i < 5 ? -20 : 540, x2 = i < 5 ? 540 : 1100, y0 = i < 5 ? 612 : 616, y2 = i < 5 ? 616 : 612;
      const x = lerp(lerp(x0, i < 5 ? 270 : 810, u), lerp(i < 5 ? 270 : 810, x2, u), u), y = lerp(lerp(y0, 690, u), lerp(690, y2, u), u);
      poly([[x - 17, y], [x + 17, y], [x + J(i), y + 36]], true); c.fillStyle = i % 3 ? "#57534a" : "#d8d1c1"; c.fill(); stroke(INK, 4);
    }
    c.restore();
  }
  function rack(withCoats) {
    poly([[40, 740], [1040, 740]]); stroke(INK, 11);
    if (withCoats) HOOKS.forEach((o, i) => {
      const x = 92 + i * 99.5, k = 0.62 + SIZE[o] * 0.2, sw = Math.sin(T * 1.6 + i * 1.9) * 0.03;
      c.save(); c.translate(x, 740); c.rotate(sw); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 16); stroke(INK, 5);
      const n = [0, 14], sh = [0, 26], a = (sd) => [sh, [sd * 34 * k, 70], [sd * 42 * k, 122]];
      coat(n, a(-1), a(1), COATS[o], k, 9999, 5, 0, i + 40); c.restore();
    }); else HOOKS.forEach((_, i) => { const x = 92 + i * 99.5; c.beginPath(); c.arc(x, 756, 13, -PI / 2, PI * 0.8); stroke(INK, 5); });
  }

  // ---------- la foule : 100 x 100 = 10 000, les dix invités en font partie ----------
  const CW = 210, CH = 253, N = 100;
  const Z1 = 13 / CH, GX = 540 + (49.5 - 50) * CW, GY = 1580 + (49.5 - 50) * CH;
  const isTen = (col, row) => (row === 50 || row === 49) && col >= 48 && col <= 52;
  const GREYS = ["#6f6b62", "#a8a294", "#d8d1c1", "#4d4a43"];
  function crowd(z, cx, cy, sx, sy, ola) {
    const buckets = GREYS.map(() => new Path2D()), ink = new Path2D(), heads = new Path2D();
    let coral = null;
    for (let r = 0; r < N; r++) for (let q = 0; q < N; q++) {
      const ten = isTen(q, r); if (ten && z > 0.25) continue;
      const wx = 540 + (q - 50) * CW + (ten ? 0 : (hash(r * 131 + q * 17) - 0.5) * 120 + (r % 2 ? 40 : -40)), wy = 1580 + (r - 50) * CH + (ten ? 0 : (hash(r * 19 + q * 151) - 0.5) * 60), h0 = hash(r * 100 + q + 3);
      let x = (wx - cx) * z + sx, y = (wy - cy) * z + sy;
      const k = (0.75 + h0 * 0.45) * z;
      if (x < -120 * k || x > W + 120 * k || y < -20 || y - 320 * k > H) continue;
      if (ola) y -= Math.max(0, Math.sin(q * 0.11 - T * 7 + r * 0.02)) * ola * 170 * z;
      if (z < 0.02) { buckets[Math.floor(h0 * 4) % 4].rect(x - 60 * z, y - 290 * z, 120 * z, 250 * z); continue; }
      const far = z < 0.09; // de loin : une tête et un manteau, sans fils
      if (!far) { ink.moveTo(x - 26 * k, y); ink.lineTo(x, y - 112 * k); ink.lineTo(x + 26 * k, y); ink.moveTo(x, y - 112 * k); ink.lineTo(x, y - 205 * k);
      const up = ola > 0 && Math.sin(q * 0.11 - T * 7 + r * 0.02) > 0.4, ay = up ? -300 : -110;
      ink.moveTo(x - 62 * k, y + ay * k); ink.lineTo(x, y - 192 * k); ink.lineTo(x + 62 * k, y + ay * k); }
      const isCoral = q === 52 && r === 50, b = isCoral ? new Path2D() : buckets[Math.floor(hash(r * 7 + q * 13) * 4)];
      b.moveTo(x - 30 * k, y - 202 * k); b.lineTo(x + 30 * k, y - 202 * k); b.lineTo(x + 60 * k, y - (far ? 10 : 66) * k); b.lineTo(x - 60 * k, y - (far ? 10 : 66) * k); b.closePath();
      if (isCoral) coral = b;
      const hr = (far ? 52 : 40) * k; heads.moveTo(x + hr, y - 246 * k); heads.arc(x, y - 246 * k, hr, 0, 7);
    }
    c.lineWidth = Math.max(0.9, 8 * z); c.strokeStyle = INK; c.stroke(ink);
    buckets.forEach((b, i) => { c.fillStyle = GREYS[i]; c.fill(b); });
    if (coral) { c.fillStyle = CORAL; c.fill(coral); if (z < 0.09) { c.lineWidth = 2; c.strokeStyle = CORAL; c.stroke(coral); } }
    c.fillStyle = z > 0.12 ? BG : INK; c.fill(heads); if (z > 0.12) c.stroke(heads);
  }

  // ---------- plans ----------
  const hats = [1, 0, 0, 1, 0, 0, 1, 0, 0, 1];
  const ORDER = [5, 6, 7, 8, 9, 0, 1, 3, 4, 2];
  let only = -1; // pour isoler un invité au premier plan
  function guests(fn) { for (const i of ORDER) if (only < 0 || only === i) man({ x: POS[i][0], y: POS[i][1], s: SIZE[i], own: SIZE[i], seed: i + 1, tuft: i === 2, hat: hats[i], ...fn(i) }); }

  function plates(x, y, n, k, wob) { // la pile de vaisselle : ce que Léo risque
    for (let i = 0; i < n; i++) {
      const h = i / 22, px = x + Math.sin(T * 2.6 + h * 1.3) * wob * h * h + (hash(i + 7) - 0.5) * 14 * k, py = y - i * 25 * k, w = (80 + hash(i + 31) * 22) * k;
      c.beginPath(); c.moveTo(px - w, py - 20 * k); c.quadraticCurveTo(px - w * 0.55, py, px - w * 0.4, py); c.lineTo(px + w * 0.4, py); c.quadraticCurveTo(px + w * 0.55, py, px + w, py - 20 * k); c.closePath();
      c.fillStyle = GREYS[(i * 5) % 4]; c.fill(); stroke(INK, 5 * Math.sqrt(k));
    }
  }
  function s0(t) { // Léo, le pari, la vaisselle
    c.fillStyle = LIT; c.fillRect(0, 0, W, H); party(1); rack(true);
    plates(800, 1660, 22, 1, 34);
    const g = t - 1.7, sq = g > 0 ? 1 - 0.13 * Math.exp(-5 * g) * Math.cos(g * 16) : 1, b = Math.sin(t * 9) * 0.05;
    man({ x: 380, y: 1660, s: 1.7, seed: 3, tuft: 1, ground: LIT, sq, eyes: "wide", mouth: t < 1.7 ? "wavy" : "o", look: t < 0.8 ? [0.1, 0.1] : [1, -0.5 + Math.sin(t * 4) * 0.4], tilt: b, aL: [0.75, 0.5 + b * 3], aR: t < 1.5 ? [0.8, 0.6 - b * 3] : [1.5, 2.7 + b * 4] });
    for (let i = 0; i < 2; i++) { const u = (t * 1.3 + i * 0.5) % 1; c.save(); c.globalAlpha = 1 - u; c.beginPath(); c.ellipse(300 - i * 22, 1190 + u * 90 + i * 30, 7, 12, 0.2, 0, 7); c.fillStyle = INK; c.fill(); c.restore(); }
    txt("Léo", 205, 1080, 62, INK, 0); c.beginPath(); c.moveTo(225, 1122); c.quadraticCurveTo(232, 1165, 275, 1180); stroke(INK, 6); poly([[254, 1160], [277, 1181], [248, 1190]]); stroke(INK, 6);
  }
  function s1(t) { // la fête, puis la panne
    const on = t < 1.5 || (t > 1.58 && t < 1.66);
    if (on) {
      c.fillStyle = LIT; c.fillRect(0, 0, W, H); party(1); rack(true);
      guests((i) => {
        const b = Math.sin(t * (6 + hash(i) * 2) + i * 2.1), up = i % 3 === 0;
        if (i === 2) return { ground: LIT, eyes: "happy", mouth: "grin", hop: Math.abs(b) * 12, aL: [0.5, 1.0 + b * 0.2], aR: [2.3, 2.75 + b * 0.25], tilt: 0.06 * b };
        return { ground: LIT, eyes: i % 2 ? "happy" : "dot", mouth: "smile", hop: Math.abs(b) * 16, tilt: b * 0.08, aL: up ? [2.2, 2.6 + b * 0.3] : [0.6, 1.2 + b * 0.3], aR: [0.5 + hash(i) * 1.5, 1.6 + b * 0.35] };
      });
    } else if (t < 3.3) {
      guests((i) => { // chacun cligne et regarde ailleurs, à son rythme
        const d = hash(i + 5) * 0.35, step = Math.floor((t + d) * 2.4) + i * 7;
        return { dark: true, eyes: t < 1.75 + d ? "shut" : "wide", look: [(hash(step) - 0.5) * 2, (hash(step + 50) - 0.5) * 1.2], sq: 1 };
      });
    }
  }
  function s2(t) { // bagarre dans le noir
    const k = seg(t, 3.3, 3.75), grow = spring(t - 3.45, 1.6, 6), end = seg(t, 5.55, 5.8);
    if (k < 1) guests((i) => ({ dark: true, eyes: "wide", look: [Math.sign(540 - POS[i][0]), -0.3], x: lerp(POS[i][0], 540, io(k)), y: lerp(POS[i][1], 1380, io(k)) }));
    const R = 330 * grow * (1 + end * 0.25), cx = 540 + Math.sin(t * 23) * 9, cy = 1190 + Math.cos(t * 19) * 9;
    if (R < 5) return;
    for (let i = 0; i < 9; i++) { // manteaux éjectés
      const t0 = 3.7 + i * 0.2, u = (t - t0) / 1.0; if (u < 0 || u > 1) continue;
      const a = -PI / 2 + (((i * 5) % 9) / 8 - 0.5) * 2.7, d = 230 + 820 * u, x = cx + Math.cos(a) * d, y = cy + Math.sin(a) * d + 620 * u * u;
      c.save(); c.translate(x, y); c.rotate((hash(i) - 0.5) * 14 * u); const o = i === 4 ? 2 : i;
      coat([0, -70], [[0, -58], [-46, -30], [-70, 10]], [[0, -58], [46, -30], [70, 10]], COATS[o], 1.35, 9999, 8, 0, i); c.restore();
    }
    for (let i = 0; i < 8; i++) { // bras et jambes qui dépassent
      const f = Math.floor(t * 9) + i * 11; if (hash(f) < 0.45) continue;
      const a = (i / 8) * 2 * PI + hash(f + 1) * 0.6, r0 = R * 0.8, r1 = R * 1.34, bx = Math.cos(a + 0.18) * R * 1.15, by = Math.sin(a + 0.18) * R * 1.15;
      poly([[cx + Math.cos(a) * r0, cy + Math.sin(a) * r0], [cx + bx, cy + by], [cx + Math.cos(a) * r1, cy + Math.sin(a) * r1]]); stroke(INK, 9);
      c.beginPath(); c.arc(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1, 11, 0, 7); c.fillStyle = INK; c.fill();
    }
    const lobes = 13; // nuage : contour d'encre, puis remplissage
    for (const pass of [0, 1]) for (let i = 0; i < lobes; i++) {
      const f = Math.floor(t * 10), a = (i / lobes) * 2 * PI + t * 0.9, r = R * (0.3 + 0.09 * hash(i + f * 3)), d = R * 0.72;
      c.beginPath(); c.arc(cx + Math.cos(a) * d, cy + Math.sin(a) * d * 0.82, r + (pass ? 0 : 9), 0, 7); c.fillStyle = pass ? "#2a2824" : INK; c.fill();
    }
    c.beginPath(); c.ellipse(cx, cy, R * 0.75, R * 0.62, 0, 0, 7); c.fillStyle = "#2a2824"; c.fill();
    for (let i = 0; i < 5; i++) { // spirales et yeux dans la mêlée
      const f = Math.floor(t * 6 + i * 0.5), a = i * 1.26 + hash(f * 3 + i) * 0.9, r = R * (0.3 + 0.22 * hash(f + i * 9)), x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r;
      if (i < 2) { c.beginPath(); for (let u = 0; u < 13; u += 0.4) { const q = u * 6; c.lineTo(x + Math.cos(u + t * 9) * q, y + Math.sin(u + t * 9) * q); } stroke("#a8a294", 8); }
      else { c.save(); c.translate(x, y); c.scale(1.9, 1.9); face("wide", "", [hash(f) - 0.5, 0], 8, true, 99, BG); c.restore(); }
    }
  }
  function wrongCoats(t) { // lumière : chacun découvre son manteau, avec un décalage
    guests((i) => {
      const d = 8.6 + hash(i + 20) * 0.4, u = t - d, pop = u > 0 ? 1 + 0.13 * Math.exp(-6 * u) * Math.sin(u * 22) : 0.93;
      const b = Math.sin(t * 2.2 + i * 1.7) * 0.05, base = { ground: BG, coatOf: WEARS[i], sq: pop, hat: 0 };
      if (i === 2) { // Léo : regarde son mini-manteau, puis repère le sien
        const pt = back(seg(t, 12.6, 12.95));
        return { ...base, sq: pop * (t > 12.6 ? 1 + 0.12 * Math.exp(-6 * (t - 12.6)) * Math.sin((t - 12.6) * 20) : 1), eyes: "wide", mouth: t < 9.2 ? "flat" : t < 12.55 ? "wavy" : "jaw", look: t < 9.6 ? [0, 1] : t < 11.2 ? [Math.sin(t * 5), -0.4] : [1, -0.1], tilt: t < 11.2 ? 0 : 0.1,
          aL: [1.0 - pt * 0.4, 0.7 + b], aR: [lerp(1.0, 1.5, pt), lerp(0.7, 1.62, pt) + b] };
      }
      if (i === 4) { // le géant : dernier espoir, puis verdict
        const no = t > 12.5, sh = out(seg(t, 12.5, 12.75)) * (1 - 0.35 * seg(t, 13.2, 13.5));
        return { ...base, sq: pop * (no ? 1 + 0.12 * Math.exp(-6 * (t - 12.5)) * Math.sin((t - 12.5) * 20) : 1), eyes: t > 11.2 ? "wide" : "dot", mouth: no ? "wavy" : t > 11.2 ? "flat" : "smile", look: no ? [-1, 0.1] : t > 11.9 ? [0, 1] : t > 11.2 ? [Math.sin(t * 9), 0] : [0, 1], aL: [0.7 + sh * 0.3, 0.4 + sh * 1.9], aR: [0.7 + sh * 0.3, 0.4 + sh * 1.8] };
      }
      const m = ["wavy", "o", "flat", "jaw"][i % 4], down = u < 0.75 + hash(i) * 0.5;
      return { ...base, eyes: u < 0 ? "dot" : i % 3 ? "wide" : "dot", mouth: u < 0 ? "flat" : m, look: down ? [0, 1] : [(hash(i + Math.floor(t * 1.3)) - 0.5) * 2, 0], aL: [0.5 + hash(i) * 0.6, 0.3 + hash(i + 2) * 0.9 + b], aR: [0.4 + hash(i + 3) * 0.7, 0.3 + hash(i + 4) * 1.1 - b] };
    });
  }
  const PIV = [425, 800], HALF = 190;
  function heap(x, y, k) { // un tas de stickmen : la foule, dans le plateau
    let id = 0;
    [7, 6, 5, 4, 3, 2].forEach((m, r) => { for (let i = 0; i < m; i++, id++) {
      const px = x + (i - (m - 1) / 2) * 27 * k + J(id) * 0.4, py = y - r * 30 * k, w = Math.sin(T * 5 + id * 2.4);
      poly([[px - 9 * k, py - 40 * k], [px, py - 33 * k], [px + (9 + w) * k, py - (43 + w * 5) * k]]); stroke(INK, 3 * k);
      poly([[px - 5 * k, py - 36 * k], [px + 5 * k, py - 36 * k], [px + 11 * k, py], [px - 11 * k, py]], true); c.fillStyle = id === 9 ? CORAL : GREYS[id % 4]; c.fill(); stroke(BG, 2 * k);
      c.beginPath(); c.arc(px, py - 45 * k, 9 * k, 0, 7); c.fillStyle = INK; c.fill();
    } });
  }
  const CHECK = [5, 6, 7, 8, 9, 0, 1, 3, 2];
  function crosses(t) {
    const x = (cx, cy, k, w, col) => { if (k <= 0) return; for (const [cc, ww] of [[BG, w * 2.3], [col, w]]) { poly([[cx - 26 * k, cy - 26 * k], [cx + 26 * k, cy + 26 * k]]); stroke(cc, ww); poly([[cx + 26 * k, cy - 26 * k], [cx - 26 * k, cy + 26 * k]]); stroke(cc, ww); } };
    CHECK.forEach((i, n) => x(POS[i][0], POS[i][1] - 318 * SIZE[i] - (i === 2 ? 26 : 8), back(seg(t, 9.35 + n * 0.2, 9.55 + n * 0.2)), 11, INK));
  }
  function lastCross(t) {
    const k = 2 * back(seg(t, 12.5, 12.72)), cx = POS[4][0], cy = POS[4][1] - 318 * SIZE[4] - 34; if (k <= 0) return;
    for (const [cc, ww] of [[BG, 40], [CORAL, 20]]) { poly([[cx - 26 * k, cy - 26 * k], [cx + 26 * k, cy + 26 * k]]); stroke(cc, ww); poly([[cx + 26 * k, cy - 26 * k], [cx - 26 * k, cy + 26 * k]]); stroke(cc, ww); }
  }
  function s3(t) { // verdict, puis dézoom continu de 10 à 10 000
    const k = io(seg(t, 13.6, 15.9)), z = Math.exp(Math.log(Z1) * k), cam = (1 / z - 1) / (1 / Z1 - 1);
    const cx = lerp(540, GX, cam), cy = lerp(1453, GY, cam), sx = 540, sy = lerp(1453, 1262, k);
    const ola = seg(t, 16.4, 16.8) * (1 - seg(t, 21.9, 22.3));
    if (k > 0) crowd(z, cx, cy, sx, sy, ola * 1.3);
    if (z > 0.25) {
      c.save(); c.translate(sx, sy); c.scale(z, z); c.translate(-cx, -cy);
      const pu = io(seg(t, 11.15, 11.65)) * (1 - out(seg(t, 12.85, 13.15))), q = 1 + 0.75 * pu; // la caméra se serre sur le géant
      c.translate(lerp(0, 600, pu), lerp(0, 1240, pu)); c.scale(q, q); c.translate(-lerp(0, 940, pu), -lerp(0, 1330, pu));
      if (t < 13.9) { c.globalAlpha = (1 - seg(t, 13.6, 13.9)) * (1 - cl(pu * 2)); rack(false); c.globalAlpha = 1; }
      wrongCoats(t); if (t < 13.6) crosses(t);
      if (pu > 0) { c.globalAlpha = 0.78 * pu; c.fillStyle = BG; c.fillRect(-900, -900, 3000, 3600); c.globalAlpha = 1; only = 4; wrongCoats(t); only = -1; }
      if (t < 13.6) lastCross(t); c.restore();
    }
    if (t > 16.3) { // Léo sur sa colline, sûr de lui, à côté d'une pile qui sort de l'écran
      const up = back(seg(t, 16.3, 16.75)), y = (1 - up) * 800, dn = Math.sin(t * 9);
      c.beginPath(); c.ellipse(540, 2010 + y, 560, 640, 0, 0, 7); c.fillStyle = BG; c.fill(); stroke(INK, 9);
      plates(850, 1790 + y, 45, 1, 10);
      const doubt = t > 21.2;
      man({ x: 430, y: 1800 + y, s: 1.6, own: 1.05, seed: 3, tuft: 1, coatOf: 3, hop: doubt ? 0 : Math.abs(dn) * 34, sq: doubt ? 1 : 1 + dn * 0.03, eyes: doubt ? "wide" : "happy", mouth: doubt ? "flat" : "grin", look: doubt ? [0.9, -0.5] : [0, 0], tilt: doubt ? 0.05 : dn * 0.09, aL: doubt ? [0.7, 0.4] : [2.2 + dn * 0.12, 2.75 + dn * 0.2], aR: doubt ? [0.7, 0.4] : [2.3 - dn * 0.1, 2.7 + dn * 0.25] });
    }
  }
  function txt(s, x, y, size, col, halo) {
    c.font = `800 ${size}px "Shantell Sans"`; c.textAlign = "center"; c.textBaseline = "middle";
    if (halo) { c.strokeStyle = BG; c.lineWidth = halo; c.strokeText(s, x, y); } c.fillStyle = col; c.fillText(s, x, y);
  }
  function s4(t) { // la balance
    const land = t - 15.95;
    const drop = out(seg(t, 24.95, 25.35)), rise = out(seg(t, 15.35, 15.9));
    // inclinaison : la foule fait plonger la droite, puis tout s'équilibre
    let ang = 0;
    if (land > 0) ang = 0.3 * spring(land, 0.9, 3.2);
    if (t > 19.6) ang = lerp(0.3, 0, io(seg(t, 19.6, 20.5))) - 0.13 * Math.exp(-1.9 * Math.max(0, t - 20.3)) * Math.sin(Math.max(0, t - 20.3) * 5.2);
    const dy = (1 - rise) * 1100 + drop * 1200;
    const ends = [-1, 1].map((s) => [PIV[0] + s * HALF * Math.cos(ang), PIV[1] + s * HALF * Math.sin(ang) * 1.25]);
    c.save(); c.translate(0, dy);
    poly([[PIV[0], PIV[1]], [PIV[0], 1500]]); stroke(INK, 13);
    poly([[PIV[0] - 130, 1522], [PIV[0] - 70, 1496], [PIV[0] + 70, 1496], [PIV[0] + 130, 1522]], true); c.fillStyle = "#57534a"; c.fill(); stroke(INK, 9);
    poly(ends); stroke(INK, 14); c.beginPath(); c.arc(...PIV, 17, 0, 7); c.fillStyle = CORAL; c.fill(); stroke(INK, 7);
    ends.forEach((e, i) => {
      const py = e[1] + 300, sw = Math.sin(t * 3 + i) * 3;
      poly([[e[0] - 108 + sw, py], e, [e[0] + 108 + sw, py]]); stroke(INK, 6);
      c.beginPath(); c.moveTo(e[0] - 124 + sw, py); c.quadraticCurveTo(e[0] + sw, py + 74, e[0] + 124 + sw, py); c.closePath(); c.fillStyle = "#57534a"; c.fill(); stroke(INK, 9);
    });
    if (rise > 0.5) { // Léo, seul dans son plateau, avec sa minuscule chance
      const e = ends[0], fl = land > 0 && t < 19.6 ? Math.max(0, Math.sin(cl(land / 0.55) * PI)) * 95 : 0;
      man({ x: e[0], y: e[1] + 296, s: 0.62, own: 1.05, seed: 3, tuft: 1, coatOf: 3, hop: fl, eyes: "wide", mouth: t < 19.6 ? "wavy" : t < 20.6 ? "o" : "smile", look: [t < 19.6 ? 1 : 0.2, t < 19.6 ? 0.7 : 0], aL: fl > 5 ? [2.2, 2.7] : [0.8, 1.1 + Math.sin(t * 5) * 0.12], aR: fl > 5 ? [2.4, 2.8] : [0.7, 1.3 - Math.sin(t * 5) * 0.12] });
    }
    c.restore();
    // les 10 000 tombent dans le plateau
    const e = ends[1], ty = e[1] + 298 + dy, f = seg(t, 15.55, 15.95), sqh = land > 0 ? 1 - 0.3 * Math.exp(-7 * land) * Math.cos(land * 22) : 1.12;
    if (f > 0) { c.save(); c.translate(e[0], lerp(-60, ty, f * f)); c.scale(1 / Math.sqrt(sqh), sqh); heap(0, 0, 1.08); c.restore(); }
    if (t > 16.1 && drop < 0.6) {
      const p = back(seg(t, 16.1, 16.4)), p2 = back(seg(t, 16.35, 16.65)), p3 = back(seg(t, 21.9, 22.2)), eq = back(seg(t, 20.6, 20.9));
      const lab = (str, x, y, k, col) => { if (k <= 0) return; c.save(); c.translate(x, y); c.scale(k, k); txt(str, 0, 0, 46, col, 14); c.restore(); };
      lab("1/10 000", ends[0][0], ends[0][1] + 408 + dy, p, INK); lab("10 000", ends[1][0], ends[1][1] + 408 + dy, p2, INK);
      if (eq > 0) { c.beginPath(); c.arc(PIV[0], PIV[1] + 408 + dy, 34 * eq, 0, 7); c.fillStyle = BG; c.fill(); c.save(); c.translate(PIV[0], PIV[1] + 408 + dy); c.scale(eq, eq); txt("×", 0, 0, 74, INK, 0); c.restore(); } lab("= 1", 752, PIV[1] + 408 + dy, p3, CORAL);
    }
  }
  function s5(t) {
    const k = back(seg(t, 22.4, 22.85)), y = (1 - k) * 700, stop = t - 25.5, ko = stop > 0, win = t > 24.0 && !ko;
    const q = ko ? 1 + 0.2 * Math.exp(-5 * stop) * Math.sin(stop * 20) : 1, d = Math.sin(t * 14);
    const sw = t > 26.95, sp = sw ? 1 + 0.2 * Math.exp(-6 * (t - 26.95)) * Math.sin((t - 26.95) * 22) : 1, gr = seg(t, 26.6, 26.9);
    if (sw) man({ x: 330, y: 1700, s: 1.35, own: 1.05, seed: 3, tuft: 1, coatOf: 2, sq: sp, eyes: "happy", mouth: "grin", aL: [0.9, 0.6], aR: [0.9, 0.6] });
    else man({ x: 330 + gr * 90, y: 1700 + y, s: 1.35, own: 1.05, seed: 3, tuft: 1, coatOf: 3, sq: q, hop: win ? Math.abs(d) * 46 : 0, tilt: win ? d * 0.1 : 0, eyes: win ? "happy" : "wide", mouth: ko ? "jaw" : win ? "grin" : "wavy", look: [0.25, -1],
      aL: ko ? [0.9, 0.5] : win ? [2.2, 2.7 + d * 0.3] : [0.7, 0.5], aR: gr > 0 ? [lerp(0.9, 1.5, gr), lerp(0.5, 1.5, gr)] : ko ? [0.9, 0.5] : win ? [2.3, 2.7 - d * 0.3] : [0.7, 0.5] });
    const go = t - 25.7;
    man({ x: 730, y: 1715 + y * 1.3, s: 1.62, own: 1.32, seed: 5, coatOf: sw ? 3 : 2, sq: sw ? sp : go > 0 ? 1 + 0.1 * Math.exp(-5 * go) * Math.sin(go * 18) : 1, eyes: go > 0 ? "wide" : "dot", mouth: go > 0 ? "wavy" : "flat", look: sw ? [0, 1] : [-0.3, -1], tilt: -0.08, aL: go > 0 && !sw ? [0.7, 2.6] : [0.7, 0.4], aR: [0.7, 0.4] });
  }
  function s6(t) { // Léo a récupéré son manteau et l'ouvre
    const inn = back(seg(t, 31.2, 31.65)), ant = seg(t, 32.35, 32.6) * (1 - seg(t, 32.6, 32.7)), op = back(seg(t, 32.6, 32.95));
    const cta = seg(t, 36.0, 36.4), u = t - 32.6, sq = (1 - ant * 0.12) * (u > 0 ? 1 + 0.12 * Math.exp(-5 * u) * Math.sin(u * 20) : 1);
    const x = lerp(-250, 504, inn), close = 1 - out(seg(t, 35.75, 36.0)), o = cl(op) * close;
    const s = lerp(1.95, 1.6, io(cta)), pt = back(seg(t, 36.9, 37.25)), w = Math.sin(t * 6) * 0.07;
    if (t > 36.2) {
      const g = back(seg(t, 36.5, 36.95)), h = back(seg(t, 36.2, 36.65));
      plates(175, 1720 + (1 - h) * 900, 22, 1, 34);
      man({ x: 905 + (1 - g) * 400, y: 1690, s: SIZE[4] * 1.22, own: SIZE[4], seed: 5, coatOf: 3, eyes: "wide", mouth: "o", look: [-0.5, -1], tilt: -0.08, aL: [0.75, 0.5 + w], aR: [0.75, 0.6 - w] });
    }
    man({ x, y: 1720, s, own: 1.05, seed: 3, tuft: 1, coatOf: 2, open: o, sq, eyes: t < 32.3 ? "dot" : t < 33.6 ? "wide" : "happy", mouth: t < 32.5 ? "smile" : t < 33.6 ? "o" : "grin", look: t < 32.6 ? [Math.sin(t * 5) * 0.8, 0.3] : [0.15, -0.9],
      walk: inn < 0.98 ? t * 16 : 0,
      aL: [lerp(0.8, 1.35, o), lerp(0.55, 1.15, o)],
      aR: [Math.max(lerp(0.8, 1.35, o), 1.85 * pt), Math.max(lerp(0.55, 1.15, o), (2.8 + w) * pt)] });
  }
  function s7(t) { // coupure finale : la boucle repart sur la fête
    const d = Math.floor((t - 41.5) * 4);
    man({ x: 504, y: 1720, s: 1.6, seed: 3, dark: true, eyes: t < 41.68 ? "shut" : "wide", look: [(hash(d) - 0.5) * 2, 0] });
    man({ x: 905, y: 1690, s: 1.61, seed: 5, dark: true, eyes: t < 41.78 ? "shut" : "wide", look: [-1, 0] });
  }

  window.drawFilm = (t) => {
    T = t; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.fillStyle = BG; c.fillRect(0, 0, W, H);
    if (t < 3.2) s0(t); else if (t < 6.0) s1(t - 3.1); else if (t < 8.5) s2(t - 2.7); else if (t < 22.4) s3(t);
    else if (t < 27.7) s5(t); else if (t < 37.9) s4(t - 12.5); else if (t < 47.5) s6(t - 6.7); else s7(t - 6.0);
  };
  // le compteur « 10 000 » descend vers 0 (la fausse piste) avant de claquer sur la vraie valeur
  window.teaseCount = (t) => (Math.max(0.1, 60 * Math.pow(1 - seg(t, 23.4, 25.0), 3.2))).toFixed(1).replace(".", ",") + " %";
  window.fakeCount = (t, seed) => { const v = 5 + hash(Math.floor(t * 18) * 3.1 + seed) * 90; return v.toFixed(1).replace(".", ",") + " %"; };
})();
