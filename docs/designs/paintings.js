// Famous paintings with the pets, for the wall over the fireplace: few, bold shapes, so each is clear at a glance. Baked once (day and night) in fine pixels
const PAINT = {
  supper: { w: 34, h: 15, name: "The last supper" }, mona: { w: 15, h: 19, name: "Mona Lisa" }, starry: { w: 24, h: 16, name: "The starry night" },
  scream: { w: 15, h: 19, name: "The scream" }, gothic: { w: 15, h: 19, name: "American gothic" },
};
function painting(key, night) {
  return fitted("paint" + key + night + as(me, kindOf), () => {
    const P = PAINT[key], W2 = P.w * DK, H2 = P.h * DK, c = document.createElement("canvas"); c.width = W2; c.height = H2; const x = c.getContext("2d");
    const dot = (col, i, j, w = 1, h = 1) => { x.fillStyle = col; x.fillRect(Math.round(i), Math.round(j), Math.max(1, Math.round(w)), Math.max(1, Math.round(h))); };
    const field = f => { for (let j = 0; j < H2; j++) for (let i = 0; i < W2; i++) { const q = f(i, j); if (q) dot(q, i, j); } };
    const blob = (col, cx, cy, rx, ry) => { for (let j = Math.floor(cy - ry); j <= cy + ry; j++) for (let i = Math.floor(cx - rx); i <= cx + rx; i++) if (((i + .5 - cx) / rx) ** 2 + ((j + .5 - cy) / ry) ** 2 <= 1) dot(col, i, j); };
    // a pet's head, simple: outline, face, ears of its kind, a light muzzle, two eyes, a nose. look: where the eyes look
    const head = (kind, cx, cy, r, o = {}) => {
      const C = { ...COLORS, ...PETS[kind].colors }, K = C.K, O = C.O, L = C.W || "#FFF6E8", out = (fill, a, b, rx, ry) => { blob(K, a, b, rx + 1, ry + 1); blob(fill, a, b, rx, ry); }, look = o.look || 0;
      if (kind === "bunny") for (const z of [-1, 1]) { out(O, cx + z * r * .42, cy - r * 1.25, r * .28, r * .75); blob(C.P || "#FFB7CB", cx + z * r * .42, cy - r * 1.2, r * .12, r * .5); }
      if (kind === "cat") for (const z of [-1, 1]) for (let j = 0; j < r * .9; j++) { const w = (r * .9 - j) * .55; dot(K, cx + z * r * .62 - w - 1, cy - r * .55 - j, w * 2 + 2, 1); if (w > 1) dot(j < r * .5 ? "#F4A6B4" : O, cx + z * r * .62 - w + .5, cy - r * .55 - j, w * 2 - 1, 1); }
      if (kind === "bear") for (const z of [-1, 1]) { out(O, cx + z * r * .72, cy - r * .72, r * .32, r * .32); blob(C.D, cx + z * r * .72, cy - r * .72, r * .15, r * .15); }
      if (kind === "dog") for (const z of [-1, 1]) out(C.D, cx + z * r * .92, cy - r * .05, r * .3, r * .62);
      if (kind === "cow") for (const z of [-1, 1]) { out(C.n || "#E8D2A4", cx + z * r * .5, cy - r * .95, r * .14, r * .3); out(O, cx + z * r * 1.05, cy - r * .3, r * .35, r * .2); }
      if (kind === "horse") for (const z of [-1, 1]) out(O, cx + z * r * .45, cy - r * 1.05, r * .2, r * .38);
      const ry = kind === "horse" ? r * 1.18 : r * .9; out(O, cx, cy, r, ry);
      if (kind === "horse") blob(C.h || "#F6DC98", cx - r * .1, cy - r * .85, r * .5, r * .3);
      if (kind === "cow") blob(C.D, cx + r * .4, cy - r * .35, r * .35, r * .3);
      if (kind === "cat") for (let k = -1; k <= 1; k++) dot("#C9763A", cx + k * r * .25 - .5, cy - r * .85, 1, r * .3);
      if (kind !== "cat" && kind !== "bunny") blob(kind === "cow" ? C.m : L, cx + look * .3, cy + r * .45, r * .52, r * .36);
      const e = Math.max(1, Math.round(r * .16)), ex = r * .4, ey = cy - r * .08; for (const z of [-1, 1]) { dot(K, cx + z * ex - e / 2 + look, ey - e / 2, e, e * 1.3); if (r > 6) dot("#FFFFFF", cx + z * ex - e / 2 + look, ey - e / 2, 1, 1); }
      dot(K, cx - e / 2 + look * .8, cy + r * .3, Math.max(1, e), Math.max(1, e * .7));
      if (o.mouth === "O") blob(K, cx + look * .5, cy + r * .62, r * .2, r * .26); else dot(K, cx - r * .18 + look * .5, cy + r * .58, r * .36, 1);
      if (r > 5) for (const z of [-1, 1]) dot(C.C || "#FFB0B8", cx + z * r * .62 - 1, cy + r * .22, 2, 1);
    };
    if (key === "supper") {   // a long room, the bright window in the middle, seven pets behind a white table; my pet in the middle in red and blue
      const mid = W2 / 2; field((i, j) => { if (j < 10) return "#5A4430"; const u = Math.abs(i - mid); if (u > 38) return "#7A6248"; if (u < 7 && j < 26) return "#EAF4F8"; if (u > 18 && u < 24 && j > 13 && j < 24) return "#B8D2E0"; return "#CDB890"; });
      const kinds = ["dog", "bunny", "horse", "cow", "bear", "cat"].filter(k => k !== as(me, kindOf)), robes = ["#B84A3A", "#3E6A9A", "#6A8A4A", "#C0392B", "#7A4A8A", "#C98A3A", "#3E7A7A"];
      [-3, -2, -1, 0, 1, 2, 3].forEach((s2, n) => { const cx = mid + s2 * 12.5, k = s2 ? kinds[(n > 3 ? n - 1 : n) % kinds.length] : as(me, kindOf), r = s2 ? 4 : 4.6; blob(robes[n], cx, 30, 5.5, 5); if (!s2) blob("#2E5FA8", cx + 3, 30, 2.6, 5); head(k, cx, 22 - (s2 ? 0 : 1), r, { look: s2 < 0 ? .6 : s2 > 0 ? -.6 : 0 }); });
      field((i, j) => j >= 29 && j < 35 && i > 6 && i < W2 - 7 ? (j === 29 ? "#FFFFFF" : "#EEEADF") : j >= 35 && j < 37 && i > 6 && i < W2 - 7 ? "#B8B09A" : null);
    } else if (key === "mona") {   // the hazy land, the dark dress, folded paws, a quiet smile
      field((i, j) => j < 22 ? "#C3CCA8" : j < 34 ? (Math.abs(i - 12 - Math.sin(j / 3) * 3) < 1.2 ? "#D2B276" : "#8E9A6A") : "#6E6E46");
      field((i, j) => { const u = Math.abs(i - W2 / 2); return j > 32 && u < 7 + (j - 32) * .7 ? "#3A3422" : null; });
      blob("#2A2418", W2 / 2, 24, 10.5, 9.5); field((i, j) => { const u = Math.abs(i - W2 / 2); return j > 22 && j < 40 && u > 6 && u < 11 + (j - 22) * .12 ? "#2A2418" : null; });   // long dark hair, parted in the middle, down to the shoulders
      head("cat", W2 / 2, 27, 7, {}); blob("#2A2418", W2 / 2, 19.5, 7.6, 3.2); dot("#3E3424", W2 / 2 - .5, 17, 1, 4);   // the hair over the top of the head and the parting
      for (const z of [-1, 1]) field((i, j) => j > 21 && j < 31 && Math.abs(i - W2 / 2 - z * 7.4) < 1.3 ? "#2A2418" : null);
      blob("#F2A65A", W2 / 2 - 3, 46, 3.2, 1.8); blob("#F2A65A", W2 / 2 + 3, 47, 3.2, 1.8);
    } else if (key === "starry") {   // the swirling sky, stars, the moon, a dark cypress, the village, a bear on the hill
      field((i, j) => { if (j > H2 * .68) return (i * 7) % 13 < 4 && j > H2 * .74 && j < H2 * .8 ? ((i % 3) ? "#FFD84A" : "#2A3A6A") : "#1E2A5A"; const sw = Math.abs(Math.sin(i / 7 + Math.sin(j / 5) * 1.5 + j / 10)); return sw < .15 ? "#A8D0EC" : sw < .35 ? "#4A78C0" : "#26468E"; });
      for (const [a, b, r] of [[16, 9, 3.4], [33, 7, 2.6], [47, 13, 2.6], [26, 19, 2], [57, 21, 2.2]]) { blob("#8FB8D8", a, b, r + 1.6, r + 1.6); blob("#F2D23A", a, b, r, r); blob("#FFF6B0", a, b, r * .45, r * .45); }
      blob("#F6C23A", W2 - 10, 10, 5, 5); blob("#26468E", W2 - 8, 9, 4, 4);
      field((i, j) => { const top = 3 + Math.abs(i - 9) * 3.4; return i > 4 && i < 15 && j > top ? "#1E2A14" : null; });
      head("bear", W2 * .72, H2 - 9, 4, {});
    } else if (key === "scream") {   // a red sky in waves, the blue fjord, the bridge, a bunny screaming with her paws on her cheeks
      field((i, j) => { if (j < 24) return ["#E8502A", "#F08A3A", "#F6B84A", "#E0602A"][Math.floor((j + Math.sin(i / 6) * 3) / 4) & 3]; const r2 = j - (24 + i * .55); if (i < 36 && r2 > -2 && r2 < 1) return "#6A3A22"; if (i < 36 && r2 >= 1) return "#B87A4A"; return (Math.floor(j / 3) + Math.floor(i / 9)) % 2 ? "#2A4A8A" : "#1E3A6A"; });
      dot("#1A1A2A", 9, 22, 2, 6); dot("#1A1A2A", 13, 24, 2, 6);
      field((i, j) => { const u = Math.abs(i - W2 / 2 - 2); return j > 40 && u < 5 + (j - 40) * .3 ? "#3A2E3A" : null; });
      head("bunny", W2 / 2 + 2, 33, 7, { mouth: "O" }); for (const z of [-1, 1]) { blob("#5B4A66", W2 / 2 + 2 + z * 8, 35, 2.6, 4); blob("#E8E2EE", W2 / 2 + 2 + z * 8, 35, 1.8, 3.2); }
    } else if (key === "gothic") {   // a white farmhouse with its pointed window, a bear with round glasses and a pitchfork, a cow at his side
      field((i, j) => { if (j < 16) return "#BFD6E6"; const u = Math.abs(i - W2 / 2); if (j < 30 && u < 9 + 0) { const roof = 16 + u * .9; if (j < roof) return "#BFD6E6"; if (j < roof + 1.2) return "#6A4A3A"; if (u < 2.6 && j > 20 && j < 29 && j > 20 + u * 1.3) return "#3A3A48"; return "#F2EEE2"; } if (i > W2 - 12 && j < 32) return j < 20 ? "#BFD6E6" : "#A8403A"; return j < 32 ? "#6E8A4A" : "#5A6E3E"; });
      field((i, j) => { const a2 = Math.abs(i - (W2 / 2 + 9)); return j > 36 && a2 < 9 + (j - 36) * .3 ? (a2 < 1.5 && j < 42 ? "#F2EEE2" : "#2A2A34") : null; });   // his dark jacket, white collar
      field((i, j) => { const a2 = Math.abs(i - (W2 / 2 - 8)); return j > 37 && a2 < 8 + (j - 37) * .3 ? (a2 < 2.2 && j < 40 ? "#F2EEE2" : "#5A3A2A") : null; });   // her dark dress, white collar
      head("cow", W2 / 2 - 6.5, 30, 5.6, { look: 1.2 }); head("bear", W2 / 2 + 9, 29, 6.5, {});
      for (const z of [-1, 1]) { blob("#3A2A1E", W2 / 2 + 9 + z * 2.6, 28.6, 1.9, 1.9); blob("#FFFFFF", W2 / 2 + 9 + z * 2.6, 28.6, 1.1, 1.1); } dot("#3A2A1E", W2 / 2 + 8.6, 28.2, 1, 1);   // round glasses
      dot("#8A6A3A", W2 / 2 + 3, 38, 1, H2 - 38); dot("#8A6A3A", W2 / 2, 38, 1, 4); dot("#8A6A3A", W2 / 2 + 6, 38, 1, 4); dot("#8A6A3A", W2 / 2, 41, 7, 1); for (const k of [0, 3, 6]) dot("#B9C0CC", W2 / 2 + k, 33, 1, 5);   // the pitchfork
    }
    // the gold frame
    field((i, j) => { const e = Math.min(i, j, W2 - 1 - i, H2 - 1 - j) / DK; if (e < FP) return "#7A4A1E"; if (e < 1.7) return e > 1.35 ? "#8A5A26" : e < .7 ? "#FFE39A" : (i + j) % 4 ? "#EDBB55" : "#C98F35"; if (e < 2.05) return "#FFF6E2"; return null; });
    if (night) { x.globalCompositeOperation = "source-atop"; x.globalAlpha = .28; x.fillStyle = "#1E1440"; x.fillRect(0, 0, W2, H2); x.globalAlpha = 1; x.globalCompositeOperation = "source-over"; }
    c.aw = P.w; c.ah = P.h; return c;
  });
}
