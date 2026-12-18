// Book design options for the owner (version 117). Each is 9.3 wide and 22 tall like the old shelf; gone: one book is out (he is reading it)
const OPT = new URLSearchParams(location.search).get("books") || "old";
const chunky = (R, x, b, w, h, col, mark = 0, lean = 0) => {   // a soft, rounded book standing on b: light top, darker right edge, a pale band, sometimes a heart or a star
  const rows = Math.round(h * 3); for (let j = 0; j < rows; j++) { const y = b - h + j / 3, sh = lean * (rows - j) / 3, inset = j === 0 ? FP : 0; R(j === 0 ? mix(col, "#FFFFFF", .35) : col, x + sh + inset, y, w - inset * 2, FP); R(mix(col, "#3A2440", .28), x + sh + w - FP, y, FP, FP); }
  const by = b - h * .62; R(mix(col, "#FFFFFF", .55), x + lean * h * .62 + FP, by, w - FP * 2, FP * 2);
  if (mark === 1) { const mx = x + lean * h * .35 + w / 2; R("#FFFFFF", mx - FP, b - h * .35, FP, FP); R("#FFFFFF", mx + FP * 0, b - h * .35, FP, FP); R("#FFFFFF", mx - FP / 2, b - h * .35 + FP, FP, FP); }
  if (mark === 2) { const mx = x + lean * h * .35 + w / 2 - FP / 2; R("#FFF3B0", mx, b - h * .35 - FP, FP, FP * 3); R("#FFF3B0", mx - FP, b - h * .35, FP * 3, FP); }
};
const flatB = (R, x, b, w, h, col) => { R(mix(col, "#FFFFFF", .3), x + FP, b - h, w - FP * 2, FP); R(col, x, b - h + FP, w, h - FP); R("#FFF8EC", x + w - 1, b - h + FP * 2, .8, h - FP * 3); R(mix(col, "#3A2440", .3), x, b - FP, w, FP); };
const BP = { pink: "#F2A7BC", mint: "#9FD9C0", butter: "#F6DB8C", lilac: "#C3A8E8", sky: "#9CC8EE", peach: "#F7B996", rose: "#E88FA8" };
const SHELVES = {
  old: shelfOf,
  // A: a little white bookcase with round corners, a soft pink back, chunky pastel books, a plant
  a: gone => [9.3, 22, (dot, all, c) => { const R = (col, x, y, w, h) => dot(c(col), x, y, w, h);
    R("#E9D4CF", FP, 0, 9.3 - FP * 2, FP); R("#FFF7F2", 0, FP, 9.3, 22 - FP * 2); R("#E9D4CF", FP, 22 - FP, 9.3 - FP * 2, FP); R("#F6D3DB", .8, 1, 7.7, 9.6); R("#F6D3DB", .8, 11.4, 7.7, 9.6); R("#EEC0CB", .8, 1, 7.7, FP); R("#EEC0CB", .8, 11.4, 7.7, FP);
    chunky(R, 1, 10.6, 1.7, 7, BP.mint, 1); chunky(R, 2.7, 10.6, 1.4, 6, BP.butter); if (!gone) chunky(R, 4.1, 10.6, 2, 7.6, BP.rose, 2); chunky(R, 6.1, 10.6, 1.4, 6.3, BP.lilac, 0, -.3); 
    flatB(R, 1, 21, 4.6, 1.3, BP.sky); flatB(R, 1.3, 19.7, 4, 1.2, BP.peach); R("#E39A7A", 6.2, 19, 1.8, 2); R("#F2B596", 6, 18.7, 2.2, .5); for (const [a, b2] of [[6.4, 17.4], [7.4, 17], [6.9, 16.2], [7.9, 17.9], [5.9, 18]]) { R("#7CC48A", a, b2, .9, .9); R("#5FAE72", a + .3, b2 + .5, .5, .5); }
  }],
  // B: two floating cream ledges, pastel books leaning like a fan, a star bookend, a small stack with a candle
  b: gone => [9.3, 22, (dot, all, c) => { const R = (col, x, y, w, h) => dot(c(col), x, y, w, h);
    for (const y of [9, 20]) { R("#FFF4E4", 0, y, 9.3, 1); R("#E8D6BE", 0, y + 1 - FP, 9.3, FP); R("#D9C2A6", .4, y + 1, 8.5, FP); }
    chunky(R, .4, 9, 1.6, 6.6, BP.sky); chunky(R, 2, 9, 1.4, 7.2, BP.pink, 1); if (!gone) chunky(R, 3.4, 9, 1.8, 6.4, BP.butter); chunky(R, 5.6, 9, 1.4, 5.6, BP.mint, 0, .3); for (const [a, b2] of [[7.6, 6.6], [7.2, 7.6], [8, 7.6], [7.4, 8.6], [7.8, 8.6]]) R("#FFD35A", a, b2, .6, .6); R("#FFD35A", 7.3, 7.2, 1.2, 1.4);
    flatB(R, .5, 20, 5.2, 1.3, BP.lilac); flatB(R, .8, 18.7, 4.6, 1.2, BP.mint); flatB(R, .5, 17.5, 5, 1.2, BP.peach); R("#FFF6E8", 6.8, 16.6, 1.6, 3.4); R("#E8D8C4", 8, 16.6, .4, 3.4); R("#5A4038", 7.5, 16, .3, .6); R("#FFC85A", 7.4, 15.2, .5, .8);
  }],
  // C: a woven basket hanging from a hook, book tops peeking out, a little bunting above
  c: gone => [9.3, 22, (dot, all, c) => { const R = (col, x, y, w, h) => dot(c(col), x, y, w, h);
    R("#B98A64", 4.4, 0, .5, .5); for (let i = 0; i < 8; i++) { R("#C9A27E", 4.4 - i * .55, .5 + i * .9, .4, .5); R("#C9A27E", 4.9 + i * .55, .5 + i * .9, .4, .5); }
    [BP.pink, BP.butter, BP.mint, BP.sky].forEach((col, i) => { const x = .9 + i * 2; R(col, x, 1.6 + Math.abs(i - 1.5) * .3, 1.4, .8); R(col, x + .3, 2.4 + Math.abs(i - 1.5) * .3, .8, .6); });
    chunky(R, 1, 13, 1.6, 6, BP.lilac, 1); if (!gone) chunky(R, 2.6, 13, 1.8, 6.8, BP.rose); chunky(R, 4.4, 13, 1.4, 5.6, BP.butter, 2); chunky(R, 5.8, 13, 1.7, 6.4, BP.sky); chunky(R, 7.5, 13, 1.2, 5, BP.mint);
    for (let j = 0; j < 9; j++) { const y = 12.6 + j, w = 9.3 - Math.abs(j - 2) * .12 - j * .1, x = (9.3 - w) / 2; R(j % 2 ? "#D8AE7E" : "#E6C08E", x, y, w, 1); for (let i = 0; i < w; i += 1.2) R("#C49668", x + i + (j % 2) * .6, y, .4, 1); } R("#C49668", .2, 12.4, 8.9, .6); R("#F2A7BC", .2, 15.2, 8.9, .6);
  }],
  // D: a tiny pink house: a roof with a round window, white trim, two shelves of pastel books
  d: gone => [9.3, 22, (dot, all, c) => { const R = (col, x, y, w, h) => dot(c(col), x, y, w, h);
    for (let j = 0; j < 15; j++) { const y = j / 3, w = Math.min(9.3, .8 + y * 1.75); R(j < 2 ? "#E07A92" : "#F09AAE", 4.65 - w / 2, y, w, FP); }
    R("#FFFFFF", 4.1, 2, 1.1, 1.1); R("#FFE58A", 4.3, 2.2, .7, .7); R("#FFF7F2", 0, 5, 9.3, 17); R("#F6D3DB", .8, 5.8, 7.7, 6.4); R("#F6D3DB", .8, 13, 7.7, 8.2); R("#FFF7F2", 0, 12.2, 9.3, .8); R("#EAD6D0", 0, 21.6, 9.3, .4);
    chunky(R, 1, 12.2, 1.5, 5.6, BP.butter, 2); if (!gone) chunky(R, 2.5, 12.2, 1.8, 6.2, BP.sky); chunky(R, 4.3, 12.2, 1.4, 5.2, BP.pink, 1); chunky(R, 5.7, 12.2, 1.6, 5.8, BP.mint); chunky(R, 7.3, 12.2, 1.1, 4.8, BP.lilac);
    chunky(R, 1, 21.2, 1.7, 6.6, BP.rose); chunky(R, 2.7, 21.2, 1.4, 5.8, BP.lilac, 1); flatB(R, 4.4, 21.2, 4, 1.2, BP.peach); flatB(R, 4.6, 20, 3.6, 1.2, BP.sky); R("#FFFFFF", 5.9, 17.6, 1.6, 1.8); R("#F2A7BC", 6.1, 18, 1.2, 1.2);
  }],
};
