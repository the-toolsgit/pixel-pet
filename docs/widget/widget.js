const FULL = { maxWidth: "infinity", maxHeight: "infinity" }, LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const P = (light, dark) => ({ light, dark });
const WALL = P("#CBE4FB", "#16233F"), FLOOR = P("#93D3BC", "#245650"), INK = P("#14213D", "#EEF4FF"), GRAY = P("#14213DC4", "#EEF4FFC0"), DISC = P("#F3FBFF", "#123A36");
const FISH = P("#2F56BE", "#9CBCFF"), YARN = P("#A82554", "#FF9DBB"), MOON = P("#5443B0", "#C3B5FF"), DROP = P("#0B6170", "#7FE0EA"), HEART = P("#B32424", "#FF9A94"), LEAF = P("#1F6B3A", "#8FE3A5");

// Dates, from the tested parts
const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  const p = {};
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(new Date(when))) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const partsOf = day => { const d = new Date(day * DAY); return { year: d.getUTCFullYear(), month: d.getUTCMonth() + 1, n: d.getUTCDate(), weekday: d.getUTCDay() }; };
const sayDay = (day, locale, options) => formatOf(locale, { ...options, timeZone: "UTC" }).format(new Date(day * DAY));
const daysFrom = (first, n) => Array.from({ length: n }, (_, i) => first + i);
const weekOf = (day, firstWeekday = 0) => daysFrom(day - (partsOf(day).weekday - firstWeekday + 7) % 7, 7);

// The cat: 28 x 20 pixels, put together from parts and drawn as Dots
const COLORS = { K: "#5A2A17", O: "#F7A24F", D: "#DE7B30", R: "#A82E56", W: "#FFF4E3", P: "#FFB3B8", N: "#E4687A", E: "#2A1712", S: "#FFFFFF", C: "#FF9C86", M: "#8A7448", B: "#3C63CF", F: "#8C5738", H: "#D9A06F", Y: "#E0527C", L: "#FFB7CB" };
const twin = rows => rows.map(r => r + [...r].reverse().join(""));
const HEAD = twin(["..KK.....", ".KOOK....", ".KPOOKKKK", ".KPOOODOD", "KOOOOODOD", "KOOOOOOOO", "KOOOOOOOO", "KDOOOOOOO", "KOOOOOOWW", "KDCCOOWWN", "KOCCOOWWW", ".KOOOOWWW", "..KKKOOOO"]);
const SIT = twin(["...KOOOWW", "..KOOOWWW", "..KOOOWWW", ".KOOOOWWW", ".KOODOOWW", ".KOOOKWWK", "..KKKKKKK"]);
const ROUND = twin([".KKOOOOWWWW", "KOOOOOWWWWW", "KOOOOWWWWWW", "KOOOOWWWWWW", "KOODOOWWWWW", ".KOOOOOKWWK", "..KKKKKKKKK"]);
const TAIL = { up: [17, 10, [".KKK.", "KOOOK", "KKKOK", "..KOK", ".KDDK", ".KOOK", "KOOK.", "OOK.."]], down: [17, 15, ["....KK.", "KKKKOOK", "DOODOOK", "KKKKKK."]] };
const SIDE = ["KKKKKKKKKKK..", "OODDOODDOOOOK", "OODDOODDOOOOK", "OOODOOODOOOOK", "OOOOOOOOOOOOK", "OWWWWWWWOOOOK", "KKKKKKKKOOOOK"];
const LONG = ["KOOK", "KOOK", "KWWK", "KKKK"], SHORT = ["KDDK", "KWWK", "KKKK"];
const EYES = { open: ["SE", "EE", "EE"], side: ["ES", "EE", "EE"], blink: ["..", "..", "EE"], joy: [".EE.", "E..E"], shut: ["E..E", ".EE."], sad: ["KK", "EE", "EE"] };
const MOUTH = { smile: ["WKWWKW", "WWKKWW"], calm: ["WWKKWW", "WWWWWW"], sad: ["WWKKWW", "WKWWKW"], open: ["WKKKKW", "WKNNKW", "OWKKWO"] };
// pose: sit, walk, trot, loaf. The result is a list of 560 colors
const CACHE = new Map();
const pixels = (pose, eyes, mouth, tail, flip, dirty, fat) => {
  const key = [pose, eyes, mouth, tail, flip, dirty, fat].join(), grid = Array.from({ length: 20 }, () => Array(28).fill(null));
  if (CACHE.has(key)) return CACHE.get(key);
  const put = (x, y, rows) => rows.forEach((r, j) => [...r].forEach((c, i) => { if (c !== "." && grid[y + j] && x + i < 28) grid[y + j][x + i] = COLORS[c]; }));
  const face = (x, y) => {
    put(x, y, HEAD); const w = EYES[eyes][0].length;
    if (w === 2) { put(x + 3, y + 6, EYES[eyes]); put(x + 13, y + 6, EYES[eyes]); } else { put(x + 2, y + 6, EYES[eyes]); put(x + 12, y + 6, EYES[eyes]); }
    put(x + 6, y + 10, MOUTH[mouth]);
    if (dirty) { put(x + 2, y + 4, ["MM", ".M"]); put(x + 12, y + 3, ["MMM", ".MM"]); }
  };
  const hump = y => { if (fat) { put(13, y - 2, ["KKKKKKKKK", "OODDOODDOOK"]); put(13, y, ["OODDOODDOOOK"]); } };
  if (pose === "sit") { const [x, y, rows] = TAIL[tail]; put(x + (fat ? 4 : 3), y, rows); put(fat ? 1 : 3, 13, fat ? ROUND : SIT); face(3, 0); if (dirty) put(8, 15, ["MM", ".MM"]); }
  else if (pose === "loaf") { put(13, 12, SIDE); hump(12); put(13, 18, ["OOOOOOOOOOOOK", "KKKKKKKKKKKK."]); put(19, 15, ["KKKKKK", "KDOODO", "KKKKKK"]); face(0, 7); put(2, 19, ["KKKKKKKKKKKKKK"]); }
  else {
    const a = pose === "walk";
    put(23, a ? 3 : 4, [".KKK", "KOOK", "KDOK", "KOK.", "KOK.", "KOK."]); put(13, 9, SIDE); put(23, 9, ["OOK"]); hump(9);
    put(a ? 17 : 22, 16, SHORT); put(a ? 22 : 17, 16, LONG); put(a ? 10 : 5, 16, SHORT); put(a ? 5 : 10, 16, LONG);
    put(5, 13, ["KOOWWOOOO", "KOOWWOOOO", "KOOOOOOOO"]); if (fat) put(9, 14, ["OWWWWWWWWWWWWWOO", "KWWWWWWWWWWWWWOK", "KWWWWWWWWWWWWWWK", ".KKKKKKKKKKKKKK."]); face(0, a ? 1 : 0);
    if (dirty) put(16, 11, ["MMM", ".MM"]);
  }
  const out = grid.map(r => (flip ? r.reverse() : r)).flat();
  CACHE.set(key, out); return out;
};
const art = (rows, cell, o = {}) => {
  const { color, under, ...rest } = o, w = rows[0].length * cell, h = rows.length * cell, data = rows.join("").split("").map(c => (c === "." ? null : color ? ("AL".includes(c) ? 0.45 : 1) : COLORS[c]));
  const layer = more => Dots({ data, columns: rows[0].length, gap: 0, shape: "square", empty: "clear", width: w, height: h, ...(color ? { color } : {}), ...more });
  return color ? layer(rest) : ZStack({ width: w, height: h, ...rest }, layer({ data: data.map(v => v && 1), color: o.under, offset: { x: 0.3, y: 0.3 } }), layer());
};
const DISH = ["BBBBBBBBBB", ".BBBBBBBB.", ".BBBBBBBB.", "..BBBBBB.."], BOWL = [["..FFFFFF..", ".FFFFFFFF.", ...DISH], ["..........", "...FFFF...", ...DISH], ["..........", "..........", ...DISH]];
const BALL = ["..YYYY..", ".YLLYYY.", "YLYYYRRY", "YYYRRYYY", "YYRYYYRY", "YRYYRRYY", ".YYRYYY.", "..YYYY.."];
const POOP = ["...FF...", "..FHFF..", ".FFFFFF.", ".FHFFFF.", "FFFFFFFF", "FHHFFFFF"];
const BOOK = ["BSSSSBSSSSB", "BSKKSBSKKSB", "BSSSSBSSSSB", "BSKKSBSKKSB", "BBBBBBBBBBB"];
const BITS = { study: [".NNN.", "NAANN", "NANNN", ".NNN.", ".NNN."], ill: ["N.N.N", ".NNN.", "NNANN", ".NNN.", "N.N.N"], food: [".N.N.", "NNNNN", "NNNNN", ".NNN.", "..N.."], clean: [".UUU.", "UAA.U", "UA..U", "U...U", ".UUU."], health: [".NNN.", "NNANN", "NAAAN", "NNANN", ".NNN."], fun: ["..G..", "..G..", "GGGGG", ".GGG.", ".G.G."], rest: ["AAAAA", "...A.", "..A..", ".A...", "AAAAA"] };

const BIT_COLOR = { study: P("#D98E04", "#FFD35C"), ill: P("#3B8A3F", "#8FE08A"), food: "#E4687A", clean: P("#2F86CC", "#9AD4FF"), health: "#D93A4A", fun: P("#D98E04", "#FFD35C"), rest: P("#14213D", "#EEF4FF") };

// Needs: each has 5 marks. h: how many hours 1 mark lasts
const HOUR = 3600000, MAX = 5, KINDS = ["food", "fun", "study", "rest", "clean", "health"];
const NEED = {
  food: { name: "Food", h: 0.75, color: FISH, act: "feed", verb: "Feed", icon: "bowl-food", mark: [".###..#", "#.####.", "#######", "#####.#", ".###..."] },
  fun: { name: "Fun", h: 0.6, color: YARN, act: "play", verb: "Play", icon: "tennis-ball", mark: [".###...", "##.##..", "#.###..", "#####..", ".###..."] },
  study: { name: "Smarts", h: 1.25, color: LEAF, act: "study", verb: "Study", icon: "book-open", mark: ["##.##..", "#####..", "#####..", "#####..", "..#...."] },
  rest: { name: "Energy", h: 1, color: MOON, act: "sleep", verb: "Sleep", icon: "moon", mark: [".##....", "##.....", "##.....", "###.#..", ".###..."] },
  clean: { name: "Clean", h: 1.25, color: DROP, act: "wash", verb: "Wash", icon: "shower", mark: ["..#....", ".###...", "#####..", "#####..", ".###..."] },
  health: { name: "Health", h: 0.75, color: HEART, act: "heal", verb: "Heal", icon: "first-aid-kit", mark: [".#.#...", "#####..", "#####..", ".###...", "..#...."] },
};
const NAP_H = 0.2;   // asleep, 1 mark of energy comes back in this time
const POOP_MS = 6 * 60000, POOPS = 3;   // each meal comes out after 6 minutes, makes the cat 1 mark dirtier and lies there until the next wash
const FAT_H = 1.5, CHUBBY = 3, HEAVY = 4;   // fat: 0 to 5. 1 mark goes in FAT_H hours, and from HEAVY on it costs health

// The level of each need at a moment. Health falls while food or clean is empty, and while the cat is far too heavy
const levels = (s, now) => {
  const real = Math.max(0, now - (s.at || now)) / HOUR, v = { study: 3, ...s.v }, fat = s.fat || 0, out = (s.due || []).filter(at => at <= now), poop = Math.min(POOPS, (s.poop || 0) + out.length);
  const full = (MAX - v.rest) * NAP_H, asleep = s.asleep && real < full;   // it wakes by itself when rested
  const hours = real - (s.asleep ? Math.min(real, full) / 2 : 0), down = (kind, hrs = hours) => Math.max(0, v[kind] - hrs / NEED[kind].h);   // asleep, the rest falls half as fast
  const rest = asleep ? v.rest + real / NAP_H : s.asleep ? Math.max(0, MAX - (real - full) / NEED.rest.h) : down("rest");
  const bad = Math.min(v.food * NEED.food.h, out.length && v.clean > 0 ? Math.max((out.at(-1) - s.at) / HOUR, (v.clean - out.length) * NEED.clean.h) : v.clean * NEED.clean.h), heavy = Math.min(real, Math.max(0, fat - HEAVY) * FAT_H);
  return { food: down("food"), fun: down("fun"), study: down("study"), rest, clean: Math.max(0, down("clean") - out.length), health: down("health", Math.max(0, hours - bad) + heavy), asleep, fat: Math.max(0, fat - real / FAT_H), poop };
};
const settle = ctx => { const s = ctx.state, { asleep, fat, poop, ...v } = levels(s, ctx.now); if (!s.born) s.born = ctx.now; s.v = v; s.fat = fat; s.poop = poop; s.due = (s.due || []).filter(at => at > ctx.now); s.asleep = asleep; s.at = ctx.now; };
const say = (ctx, word, kind, bad = false) => { ctx.state.bad = bad; ctx.state.say = word; ctx.state.kind = kind; ctx.state.sayAt = ctx.now; };
const lift = (ctx, kind, by) => { const v = ctx.state.v; v[kind] = Math.min(MAX, v[kind] + by); };
const drop = (ctx, costs) => { const v = ctx.state.v; for (const k in costs) v[k] = Math.max(0, v[k] - costs[k]); };
const harm = (ctx, kind) => { drop(ctx, { health: 1 }); ctx.state.ill = kind; };   // too much of a thing makes it sick
const wakeUp = ctx => { settle(ctx); const s = ctx.state; s.asleep = false; s.hop = s.hop ? 0 : 1; return s; };
const tooSick = ctx => { const s = ctx.state, sick = Math.ceil(s.v.health - 0.02) <= 2; if (sick) say(ctx, s.say === "Too sick" ? "Heal me" : "Too sick", "health", true); return sick; };
const ILL = { food: "Tummy ache", fun: "Worn out", study: "Headache" };
const look = (s, now) => {
  const { asleep, fat, poop, ...v } = levels(s, now), n = Object.fromEntries(KINDS.map(k => [k, Math.ceil(v[k] - 0.02)]));
  const low = ["fun", "study", "food", "clean", "rest"].reduce((a, k) => (n[k] < n[a] ? k : a));
  const state = asleep ? ["sleep", "Asleep", "rest"] : n.health <= 2 ? ["sick", ILL[s.ill] || "Sick", "health"] : n.food <= 2 ? ["hungry", n.food ? "Hungry" : "Starving", "food"] : n.rest <= 1 ? ["sleepy", "Sleepy", "rest"]
    : poop ? ["fine", "Pooped", "clean"] : n.clean <= 1 ? ["fine", "Dirty", "clean"] : n.fun <= 2 ? ["bored", "Bored", "fun"] : n.study <= 1 ? ["fine", "Curious", "study"] : fat >= CHUBBY ? ["fine", "Chubby", "fun"] : n[low] >= 4 ? ["happy", "Happy", low] : ["fine", "Fine", low];
  const step = !asleep && s.say && now >= s.sayAt ? SCENE.findIndex(ms => now - s.sayAt < ms) : -1;   // after a tap: scene 0, 1, 2, then idle
  return { v, n, fat, poop, asleep, step, dirty: n.clean <= 1, need: state[2], mood: state[0], word: step >= 0 ? s.say : state[1], kind: step >= 0 ? s.kind : state[2] };
};
const SCENE = [2000, 4000, 7000], SLOT = 300000;
// After a tap the cat is lively for a moment: a new move at each of these seconds. Then one every 5 minutes
const LIVE = [2, 4, 7, 14].map(x => x * 1000);
const beat = (s, now) => { const i = LIVE.findIndex(ms => now - s.at < ms); return i >= 0 && now >= s.at ? i : Math.floor(now / SLOT); };
// What the cat does now. x: 0 to 1 along its floor, y: pixels up
const IDLE = [
  { pose: "sit", eyes: "open", tail: "up", x: 0.35 }, { pose: "walk", flip: 1, eyes: "side", x: 0.7 }, { pose: "sit", eyes: "joy", tail: "down", x: 1 }, { pose: "trot", eyes: "open", x: 0.5, ball: 0 },
  { pose: "loaf", eyes: "blink", x: 0.15 }, { pose: "trot", flip: 1, eyes: "joy", x: 0.6, y: 2 }, { pose: "loaf", flip: 1, eyes: "open", x: 0.9 }, { pose: "walk", eyes: "side", x: 0.2 },
  { pose: "trot", flip: 1, eyes: "open", x: 0.8, y: 1, ball: 0.95, up: 5 }, { pose: "sit", eyes: "shut", tail: "down", x: 0.6 }, { pose: "trot", eyes: "joy", x: 0.1, y: 2, ball: 0.1, up: 8 },
];
const doing = (s, l, now) => {
  const i = beat(s, now), hop = s.hop ? 1 : 0, at = l.step, base = { mouth: "calm", tail: "up", y: 0, ball: 0, bowl: 2, flip: 0, bits: null };
  if (at >= 0 && s.bad && (at || l.mood === "sick")) return { ...base, pose: "loaf", eyes: at % 2 ? "shut" : "sad", mouth: "sad", x: 0.3, bits: "ill", rise: at };
  if (at >= 0 && l.kind === "study") return { ...base, pose: "sit", tail: (at + hop) % 2 ? "down" : "up", x: 0.4, eyes: ["side", "blink", "joy"][at], mouth: at === 2 ? "smile" : "calm", book: true, bits: at ? "study" : null, rise: at };
  if (at >= 0 && l.kind === "food") return { ...base, pose: at === 1 ? "walk" : "trot", flip: 1, x: "bowl", eyes: at === 2 ? "joy" : "open", mouth: ["open", "calm", "smile"][at], bowl: at, y: at === 2 && hop ? 2 : 0, bits: at ? "food" : null, rise: at };
  if (at >= 0 && l.kind === "fun") { const right = (hop + at) % 2; return { ...base, pose: at === 2 ? "sit" : "trot", flip: right, x: right ? 0.85 : 0.1, y: at === 2 ? 0 : 2, eyes: at === 2 ? "joy" : "open", mouth: at ? "smile" : "open", ball: right ? 1 : 0, up: at === 2 ? 0 : 12, bits: at === 2 ? "fun" : null, rise: 1 }; }
  if (at >= 0 && l.kind === "clean") return { ...base, pose: "sit", tail: at % 2 ? "down" : "up", x: 0.4, y: (at + hop) % 2, eyes: at === 2 ? "joy" : "shut", mouth: at === 2 ? "smile" : "calm", bits: at === 2 ? "fun" : "clean", rise: at };
  if (at >= 0) return { ...base, pose: "sit", tail: (at + hop) % 2 ? "down" : "up", x: 0.4, y: at === 1 ? 3 : 0, eyes: at ? "joy" : "open", mouth: at ? "smile" : "calm", bits: l.kind === "health" ? (at === 2 ? "food" : "health") : null, rise: at };
  if (l.mood === "sleep") return { ...base, pose: "loaf", eyes: "shut", x: 0.4, bits: "rest", rise: i % 3 };
  if (l.mood === "sick") return { ...base, pose: "loaf", eyes: i % 2 ? "shut" : "sad", mouth: "sad", x: i % 4 < 2 ? 0.3 : 0.4, bits: "ill", rise: i % 3 };
  if (l.mood === "hungry") return { ...base, ...(i % 2 ? { pose: "walk", flip: 1, x: "bowl" } : { pose: "sit", tail: i % 4 ? "down" : "up", x: 0.45 }), eyes: i % 4 === 2 ? "sad" : "open", mouth: i % 3 ? "open" : "sad" };
  if (l.mood === "sleepy") return { ...base, pose: i % 2 ? "loaf" : "sit", tail: "down", eyes: "blink", mouth: i % 3 ? "calm" : "open", x: 0.3 };
  return { ...base, ...IDLE[i % IDLE.length], mouth: l.mood === "bored" ? "sad" : l.mood === "happy" ? "smile" : "calm" };
};
// The cat and its things, placed in a box from `left` to `right`, with their feet on `ground`
const stage = (ctx, l, { left: wall, right, ground, cell, things = true }) => {
  const pile = cell > 5 ? 2.5 : 2, left = things ? wall + l.poop * pile * 9 : wall, s = ctx.state, d = doing(s, l, ctx.now), w = 28 * cell, h = 20 * cell, small = Math.max(2, Math.round(cell * 0.75 * 3) / 3);
  const bowlX = right - 10 * small, from = things ? left + 5 * small : left, to = Math.max(left, right - w), x = d.x === "bowl" ? (things ? bowlX - 26 * cell : to) : from + (to - from) * d.x;
  const move = { curve: "bouncy", duration: 0.9, value: [d.pose, x, d.y, l.step, s.sayAt].join() }, at = (px, py) => ({ offset: { x: Math.round(px), y: Math.round(py) }, animation: move });
  const data = pixels(d.pose, d.eyes, d.mouth, d.tail, d.flip ? 1 : 0, l.dirty, l.fat >= CHUBBY), layer = o => Dots({ data, columns: 28, gap: 0, shape: "square", empty: "clear", width: w, height: h, accentable: true, ...o });
  const bx = x + (d.flip ? 5.4 : 22) * cell, by = ground - h - d.y * cell, bit = (i, dx, dy) => art(BITS[d.bits], small * (i ? 0.75 : 1), { id: "bit" + i, color: BIT_COLOR[d.bits], transition: "scale", ...at(bx + dx * cell, by + (dy - d.rise * 2) * cell) });
  return [
    things ? art(BOWL[d.bowl], small, { under: COLORS.B, ...at(bowlX, ground - 6 * small + 1) }) : null,
    things ? art(BALL, small * 0.8, { under: COLORS.Y, ...at(left + (bowlX - 8 * small - left) * d.ball, ground - 6.4 * small - (d.up || 0) * cell + 1), rotation: d.ball * 360 }) : null,
    ZStack({ width: w, height: h, label: "Cat", ...at(x, by) }, layer({ ...(ctx.family === "extraWide" ? { data: data.map(v => v && 1), color: COLORS.O } : {}), offset: { x: 0.4, y: 0.4 } }), layer()),
    d.book ? art(BOOK, cell, { under: COLORS.B, label: "Book", ...at(x + 6.5 * cell, ground - 5 * cell) }) : null,
    d.bits ? [bit(0, 0, 5), bit(1, d.flip ? 0.6 : 3, 1)] : null,
    daysFrom(0, things ? l.poop : Math.min(1, l.poop)).map(i => art(POOP, pile, { id: "poop" + i, under: COLORS.F, label: "Poop", transition: "scale", offset: { x: (things ? wall : 24) + i * pile * 9, y: ground + (things ? (cell > 5 ? 4 : 1) : 15) - 6 * pile } })),
  ];
};

// What comes next for the cat, as a clock that runs
const soon = (s, l, now) => {
  const until = (kind, level) => now + Math.max(60000, (l.v[kind] - level) * NEED[kind].h * HOUR);
  if (l.asleep) return ["Wakes in", now + Math.max(60000, (MAX - l.v.rest) * NAP_H * HOUR)];
  if (l.n.health <= 2) return null;
  if (l.n.food > 2) return [["Hungry in", "food", 2], ["Sleepy in", "rest", 1], ["Dirty in", "clean", 1], ["Bored in", "fun", 2], ["Curious in", "study", 1]]
    .filter(([, k, low]) => l.n[k] > low).map(([word, k, low]) => [word, until(k, low + 0.02)]).sort((a, b) => a[1] - b[1])[0];   // what comes first
  return l.n.food ? ["Starving in", until("food", 0.02)] : ["Sick in", until("health", 2.02)];
};

widget = {
  layout: 2,
  initialState: { born: 0, at: 0, v: { food: 1, fun: 3, rest: 4, clean: 4, health: 5 }, asleep: false, days: {}, hop: 0, say: "", kind: "food", sayAt: 0, fat: 0, ill: "", bad: false, poop: 0, due: [] },
  leftOut: { small: ["heal"] },   // small has 1 key, for what the cat needs now: Heal comes up there when it is sick
  refreshMinutes: 30,
  async load(ctx) { if (!ctx.state.born) settle(ctx); },
  relevantNow(ctx) { const l = look(ctx.state, ctx.now); return !l.asleep && (l.need === "health" || l.n.food <= 2); },
  timeline(ctx) {   // the moves after a tap, then a new pose and place every 5 minutes, later every 10, and the moment when the next need comes up
    const s = ctx.state, next = soon(s, look(s, ctx.now), ctx.now), events = [...(next ? [next[1]] : []), ...(s.due || [])].map(at => at + 1000), live = LIVE.map(ms => s.at + ms).filter(at => at > ctx.now);
    const big = ctx.family.startsWith("extra"), all = [...live], end = ctx.now + 12 * SLOT;   // the memory of a widget is small
    for (let at = live.at(-1) ?? ctx.now; at < end; all.push(at)) {
      const step = big || all.length > live.length + 4 ? 2 * SLOT : SLOT;
      at = Math.min(...events.filter(e => e >= at + SLOT && e < at + step + SLOT), at + step + (events.some(e => e >= at + SLOT && e < at + step + SLOT) ? SLOT : 0));
    }
    return all.map(at => ({ at, state: {} }));
  },
  // Each action costs something else, and too much of a good thing costs health
  actions: {
    feed(ctx) {
      const s = wakeUp(ctx), today = dayOf(ctx.now, ctx.timeZone), over = s.v.food > MAX - 0.6;
      s.due = [...s.due, ctx.now + POOP_MS].slice(-POOPS); lift(ctx, "food", 1); drop(ctx, { clean: 0.5, rest: 0.5 }); s.fat = Math.min(MAX, s.fat + (over ? 1 : 0.4));
      s.days = Object.fromEntries(Object.entries({ ...s.days, [today]: (s.days[today] || 0) + 1 }).filter(([day]) => +day > today - 8));
      if (!over) return say(ctx, "Yum!", "food");
      harm(ctx, "food"); say(ctx, s.say === "Too full" ? "Burp!" : "Too full", "food", true);
    },
    play(ctx) {
      const s = wakeUp(ctx); if (tooSick(ctx)) return;
      const over = s.v.fun > MAX - 0.6 || s.v.rest < 1;
      lift(ctx, "fun", 1.5); drop(ctx, { clean: 0.75, rest: 0.75, food: 0.5 }); s.fat = Math.max(0, s.fat - 0.75);
      if (!over) return say(ctx, "Whee!", "fun");
      harm(ctx, "fun"); say(ctx, s.say === "Too much" ? "Ouch!" : "Too much", "fun", true);
    },
    study(ctx) {
      const s = wakeUp(ctx); if (tooSick(ctx)) return;
      const over = s.v.study > MAX - 0.6 || s.v.rest < 1;
      lift(ctx, "study", 1.5); drop(ctx, { fun: 1, rest: 0.5 });
      if (!over) return say(ctx, s.say === "Reading" ? "Aha!" : "Reading", "study");
      harm(ctx, "study"); say(ctx, s.say === "Too hard" ? "Ouch!" : "Too hard", "study", true);
    },
    sleep(ctx) {
      settle(ctx); const s = ctx.state; s.hop = s.hop ? 0 : 1;
      if (s.asleep) { s.asleep = false; return say(ctx, "Hello!", "rest"); }
      if (s.v.rest > MAX - 0.2) return say(ctx, s.say === "Awake!" ? "No nap" : "Awake!", "rest");
      s.asleep = true; s.say = "";
    },
    wash(ctx) { const s = wakeUp(ctx); s.poop = 0; lift(ctx, "clean", 2.5); drop(ctx, { fun: 0.5 }); say(ctx, s.say === "Splash" ? "Shiny!" : "Splash", "clean"); },
    heal(ctx) { const s = wakeUp(ctx); lift(ctx, "health", 3); drop(ctx, { fun: 0.5 }); s.ill = ""; say(ctx, s.say === "Better" ? "Phew!" : "Better", "health"); },
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => { const n = look(ctx.state, ctx.now).n.food; return Gauge({ value: n, max: MAX, valueLabel: String(n), label: "Food", style: "circularCapacity" }); },
    rectangular: ctx => { const l = look(ctx.state, ctx.now), k = l.need; return VStack({ align: "leading", spacing: 3, ...LEFT },
      HStack({ spacing: 4 }, Icon("cat", { font: 14, style: "fill" }), Text(l.word, { font: 15, weight: "semibold", lineLimit: 1 })),
      Text(NEED[k].name + " " + l.n[k] + " of " + MAX, { font: 15, lineLimit: 1 }),
      Progress({ value: l.n[k], total: MAX })); },
    inline: ctx => Text("Cat: " + look(ctx.state, ctx.now).word),
  },
  control: ctx => ({ title: "Feed the cat", value: "Food " + look(ctx.state, ctx.now).n.food + " of " + MAX, icon: "paw-print", action: "feed" }),
  render(ctx) {
    const s = ctx.state, l = look(s, ctx.now), fam = ctx.family, W = ctx.width, H = ctx.height, today = dayOf(ctx.now, ctx.timeZone);
    const hour = +formatOf("en-US", { timeZone: ctx.timeZone, hour: "numeric", hourCycle: "h23" }).format(new Date(ctx.now)), night = hour >= 20 || hour < 7;
    const c = pair => (night ? pair.dark : pair), ink = c(INK), gray = c(GRAY);   // in the evening the room goes dark
    const t = (v, font, weight, o = {}) => Text(String(v), { font, weight, color: ink, lineLimit: 1, ...o }), soft = (v, font = 13, o = {}) => t(v, font, "regular", { color: gray, ...o });
    const weight = ctx.units?.system === "metric" ? (4 + l.fat).toFixed(1) + " kg" : Math.round(9 + 2 * l.fat) + " lb";
    const age = t("Day " + (today - dayOf(s.born || ctx.now, ctx.timeZone) + 1) + ", " + weight, 15, "semibold", { fixedSize: true });
    const room = (floor, ...kids) => ZStack({ align: "topLeading", fullBleed: true, padding: 0, containerBackground: { linear: [c(WALL), c(WALL)] }, tint: c(FISH), color: ink, design: "rounded", lineGap: 3, ...FULL, frameAlign: "topLeading" },
      Rectangle({ fill: c(FLOOR), width: W, height: H - floor, offset: { x: 0, y: floor } }), kids);
    const strip = (kind, cell) => Dots({
      data: [0, 1, 2, 3, 4].flatMap(r => [0, 1, 2, 3, 4].flatMap(i => [...NEED[kind].mark[r].split("").map(m => (m === "#" ? (i < l.n[kind] ? 1 : 0) : null)), null])),
      columns: 40, gap: 0, shape: "square", color: c(NEED[kind].color), empty: { color: ink, opacity: 0.18 }, width: 40 * cell, height: 5 * cell, label: NEED[kind].name + " " + l.n[kind] + " of 5" });
    // 1 key for each need, in a ring that shows how much is left. The one that the cat needs now is solid
    const key = (kind, d, word) => {
      const wake = kind === "rest" && l.asleep, verb = wake ? "Wake" : NEED[kind].verb, on = l.need === kind, full = d - 4;
      const face = ZStack({ width: d, height: d },
        Circle({ fill: on ? ink : c(DISC), width: d, height: d }),
        Circle({ stroke: { color: on ? c(WALL) : ink, opacity: 0.2 }, lineWidth: 3, width: full, height: full }),
        Circle({ trim: [0, Math.min(1, l.v[kind] / MAX)], stroke: on ? c(WALL) : c(NEED[kind].color), lineWidth: 3, rotation: -90, width: full, height: full, hidden: l.v[kind] < 0.1 }),
        Icon(wake ? "sun" : NEED[kind].icon, { label: verb, font: 17, style: "fill", color: on ? c(WALL) : ink }));
      return Button({ action: NEED[kind].act, style: "plain", hidden: kind === "health" && l.n.health >= MAX }, word ? VStack({ spacing: 4, width: 42 }, face, t(verb, 13, on ? "bold" : "regular")) : face);
    };
    const keys = (d, word) => HStack({ spacing: 0, maxWidth: "infinity" }, KINDS.map((k, i) => [i ? Spacer({ minLength: 0 }) : null, key(k, d, word)]).flat());
    const next = soon(s, l, ctx.now);
    const clock = font => (next ? Text({ timerInterval: [ctx.now, next[1]], countsDown: true, font, weight: "semibold", color: ink, monospacedDigit: true, lineLimit: 1, fixedSize: true }) : t("now", font, "semibold"));
    const label = next ? next[0] : "Needs care";

    if (fam === "small") return room(122, stage(ctx, l, { left: 2, right: 108, ground: 142, cell: 11 / 3, things: false }),
      VStack({ align: "leading", spacing: 6, padding: { top: 18, leading: 20 } }, t(l.word, 17, "bold"), strip(l.kind, 2)),
      VStack({ width: W - 16, height: H - 16, frameAlign: "bottomTrailing" }, key(l.need, 40)));

    if (fam === "medium") return room(101, stage(ctx, l, { left: 122, right: W - 14, ground: 104, cell: 11 / 3 }),
      VStack({ align: "leading", spacing: 4, padding: { top: 16, leading: 20 } }, t(l.word, 20, "bold"), strip(l.kind, 2), soft(label, 13, { margin: { top: 4 } }), clock(13)),
      VStack({ width: W, height: H - 16, padding: { horizontal: 20 }, frameAlign: "bottom" }, keys(38)));

    const top = VStack({ align: "leading", spacing: 8 }, HStack({ maxWidth: "infinity" }, t(l.word, 28, "bold", LEFT), age),
      HStack({ spacing: 6, maxWidth: "infinity" }, strip(l.kind, 3), Spacer({ minLength: 4 }), soft(label, 13), clock(13)));
    const week = h => { const days = weekOf(today), most = Math.max(5, ...days.map(d => s.days[d] || 0)); return VStack({ align: "leading", spacing: 10, maxWidth: "infinity" }, t("Meals this week", 15, "semibold"),
      HStack({ spacing: 0, align: "bottom", maxWidth: "infinity" }, days.map(day => { const n = s.days[day] || 0, name = sayDay(day, ctx.locale, { weekday: "short" }), on = day === today;
        return VStack({ spacing: 6, maxWidth: "infinity" }, VStack({ spacing: 4, height: h, frameAlign: "bottom" }, n || on ? t(n, 13, on ? "bold" : "regular") : null, Capsule({ fill: n || on ? c(FISH) : { color: ink, opacity: 0.25 }, width: 16, height: Math.max(16, (n / most) * (h - 20)) })), t(name, 13, on ? "bold" : "regular")); }))); };

    if (fam === "extraWide") return room(246, stage(ctx, l, { left: 14, right: W / 2 - 20, ground: 258, cell: 8 }),
      Rectangle({ fill: c(FLOOR), width: W / 2, height: H, offset: { x: W / 2, y: 0 } }),
      HStack({ spacing: 32, padding: 20, width: W, height: H }, VStack({ spacing: 0, ...FULL }, top, Spacer({ minLength: 0 }), keys(42, true)), VStack({ spacing: 0, padding: { leading: 8 }, ...FULL }, KINDS.map(k => HStack({ height: 26, maxWidth: "infinity" }, t(NEED[k].name, 15, "regular", LEFT), ZStack({ align: "leading", width: 160, height: 10, label: l.n[k] + " of 5" }, Capsule({ fill: { color: ink, opacity: 0.2 }, width: 160, height: 10 }), Capsule({ fill: c(NEED[k].color), width: Math.max(10, 32 * l.n[k]), height: 10, hidden: !l.n[k] })))), Spacer({ minLength: 0 }), week(100))));

    const ground = fam === "large" ? 258 : 284;
    return room(ground - 12, stage(ctx, l, { left: 10, right: W - 16, ground, cell: fam === "large" ? 23 / 3 : 8 }),
      VStack({ spacing: 0, padding: 20, width: W, height: H }, top, Spacer({ minLength: 0 }), keys(42, true), fam === "large" ? null : VStack({ margin: { top: 24 }, maxWidth: "infinity" }, week(76))));
  },
};
