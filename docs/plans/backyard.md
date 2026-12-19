# Plan: the backyard in the app

## What it is
A second place next to the room. The pet lives in one of the two at a time; the app remembers which (a new saved field with "inside" as its default, so old saves load as before).

## Going in and out
- The pet walks to the door, fades out, and the screen changes with a short fade. Outside, he comes out through the porch door and down the steps. Going back in is the same in reverse.
- How you send him is the open question at the end.

## Outside, like inside
- **Buttons:** Feed, Sleep, Wash, Heal, Study and Friend work outside too. Each sends him to the right spot:
  - Feed: a bowl on the grass.
  - Sleep: the hammock.
  - Wash: the hot tub.
  - Play and fun: the lawn, with the toy.
  - Heal: on the spot.
  - Study: the table.
- **On his own:** when idle he walks around, sits by the flowers, naps in the hammock, bathes in the tub, sits at the table and watches the fireflies at night. He shows his back when walking away from you.
- **Friends:** they visit outside as well, and keep busy the same way while he does something long.
- **Taps:** tapping the lawn, tub, hammock, table and door works as in the test page.
- **Weather:** real or game weather as inside.
  - Rain falls with splashes on the stones, the tub and the birdbath.
  - Snow falls and settles on the ground, the umbrella and the tub rim.
  - Wind sways the plants, trees, grass, vines, hammock and lights by its strength.
  - Lightning flashes, and the same thunder plays.
  - In rain or snow, he goes inside on his own after a while, unless you keep him out.
- **Day and night:** from the same sky as inside (sun, moon, stars, clouds); lanterns, string lights, umbrella light, tub light, fence spotlights and fireflies at night.
- **Holidays:** a later step. The first version has none outside.
- **Sideways sitting pose:** drawn for every pet, used at the table outside (drink, book or laptop on the table) and anywhere else it fits.
- **Size:** the pictures add about 4 MB to the app. I'd shrink them first, to about 1.5 MB.

## Not outside
TV, radio, roomba, cooking, shows (spa, party, movie, magic, birthday) and window events stay inside. Starting one of them brings him in first.

## Steps
1. Shrink the backyard pictures and put them into the app.
2. Switching places, saved.
3. Walking, the tub, the hammock and the table.
4. Buttons and idle behaviour outside.
5. Weather, wind, day and night.
6. Friends outside.
7. The sideways pose.
8. Pictures by day and night on several animals, tests, release.

## Progress (18 Dec 2026, paused for a compact)
- The switch is in the menu: a "Backyard" / "Home" row (the owner's choice).
- Done, not yet in index.html:
  - Pieces shrunk to 4 pixels an art pixel (333 KB): `/private/tmp/claude-501/s/787469373457/scratchpad/yard/yard_app.json` (made by `shrink.py` from `pieces.json`).
  - The yard module, written but not inserted: `.../scratchpad/yard/yard_module.js`. Replace `__YARD__` with the JSON, then insert it before `function paint() {`. It has walking with routing, depth size (`cat.big`), back view walking away, the tub, hammock and table, idle outside, taps, wind, day and night, rain and snow, lights and fireflies.
- Still to do in index.html:
  - paint: at the room's start (before `if (cozyHome()) czBack();`) add `if (inYard()) { if (dinner) yardSwitch(); else { yardPaint(dark); topLayer(dark); return; } }`. Move the lines `dinner?.over?.(); tvGlow()...`, `if (shower)...` and `for (const b of bits)...` into `function topLayer(dark)`, and the `if (s.asleep) { g.fillStyle...` line into a function too. In the room, set `me.big = 0` (and `pal.big`).
  - go(): `if (inYard() && !free) return yield* yardGo(x, y, fast);`
  - idle(): `if (inYard()) return yield* yardIdle();` right after the Sleepy line.
  - sleeping() in the yard uses `yardAct("hammock", ...)` while asleep. washing() in the yard uses `yardAct("tub", ...)` for 5.5 s with bubbles.
  - together() in the yard: only talk, toss, tag, hangout. palAlone() in the yard: walk only.
  - room pointerdown, after the toy grip check: in the yard, a tap on the pet (scaled by `me.big`) pets him, anything else goes to `yardTap(x, y)`.
  - passStep(): `if (inYard()) return;` at its start.
  - Menu row `#to-yard` after Experiences: on click, close the menu and call `yardSwitch()`. Set its label at load. Going in also resets `bowl.x = 66; bowl.y = floorY(.62)`.
  - Release: VERSION and sw.js to 130, a pictures check, the tests versions, homes, friend, visit, tv.
- Later: the sideways sitting pose for every pet (for the table), snow on the umbrella and tub rim, holidays outside.
- The test page (for reference): https://claude.ai/artifact/3bxtM1T9HpRhkSttGhqYo4, source in `.../scratchpad/yard/page2.html`.

## Done (18 Dec 2026)
- Version 130: the backyard is in the app. Next: the sideways sitting pose for every pet, for the table.
