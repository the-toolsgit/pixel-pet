# Pixel Pet: rules for working here

A virtual pet (Tamagotchi style) as an installable web app. Live at https://the-toolsgit.github.io/pixel-pet/ from the `main` branch of `the-toolsgit/pixel-pet` (GitHub Pages, no build step).

Read `docs/SPEC.md` (how everything works, with the numbers) and `docs/DECISIONS.md` (what the owner chose, rejected and has not decided) before changing behavior or looks. `docs/designs/` has every design option ever shown.

## Hard rules

1. **One file, no dependencies.** All of the app is `index.html`: styles, art, rules, animation and sound, in plain JavaScript on a canvas. No framework, bundler, image files for art, or sound files.
2. **Every release raises two numbers together:** `VERSION` in `index.html` and `CACHE = "pixel-pet-N"` in `sw.js`. Without both, phones keep the old version.
3. **Never break the saved pet.** It is in `localStorage` under `pixelpet.v1` on the owner's phone, at that address. Do not rename the key, the repo or the path. New fields need a default for old saves; a removed field is deleted on load.
4. **Pushing to `main` is publishing.** First `git fetch` and build on `origin/main`: other sessions publish too. Work, test, look at pictures, then commit and push to `main`. After that poll `https://the-toolsgit.github.io/pixel-pet/sw.js` until it has the new number (1 to 2 minutes), and only then say it is live.
5. **Looks are checked by eye.** Right before publishing, run only the tests for the features that changed and the ones connected to them, by name (`python3 -u tests/test_app.py window rooms versions`), never the whole suite (over 10 minutes; the owner's rule, 16 Dec 2026). Open the pictures in `tests/out/`. For anything new that is drawn, take a picture of it on several animals, by day and at night.
6. **Numbers are balance.** Pace was tuned over many rounds. Change only what was asked, simulate it (see `test_balance`), and tell the owner the new numbers in a small table.
7. **Design questions get options first.** When the owner asks to see a design, draw 3 or 4 real options (a `?param` in a copy of the app is the best way, since it proves that it can be built), by day and at night, and wait for the choice. Do not put it in the app before that.

## How the code is laid out (`index.html`, top to bottom)

Styles; markup; helpers; art (`COLORS`, `sprite`, `PETS`, `petPic`, `HOMES`, `ART`, `TREE`, `hearth`); the pet's life (`NEED`, `fresh`, `s`, `sun`, weather, `HOLIDAYS`, `pass`, `catchUp`, `mood`); sound (`SONG`, `ambience`, `THUNDER`, `play`); the room's measures (`W`, `H`, `floorY`, `resize`); scripts (`run`, `wait`, `go`, every activity, `idle`); friends (`SCENES`, `visiting`, `leaving`); buttons (`act`); settings; touch; drawing (`paint`, `drawCat`, `drawBubble`); `physics`; `ui`; `frame`.

## Things that bite

- **Scripts are generators**, stepped once a frame. `run(script)` replaces what my pet does and resets every prop (`broom`, `arms`, `specs`, `page`, `lean`, `squat`, `z`, `shake`, `book`). A new prop on the pet must be reset there too. `run` does nothing while he is at school, unless the second argument is true.
- **`cat` is whoever acts now**: normally `me`, but the friend (`pal`) inside `as(pal, ...)`. Use `me` when you mean the owner's pet.
- **Scenes for two** go through `joint(...)` and `both(mine, his)`; a button, a tap or thunder ends them at any moment.
- **Time away** is simulated in steps of a minute by `catchUp()` calling `pass(ms, now, true)`. Anything that changes with time belongs in `pass`, with a thought for away, asleep and night.
- **Positions** are in art pixels: the room is 76 wide, the height follows the phone. Use `floorY(0..1)`, never fixed heights.
- **Things on the floor** are drawn in order of their y in `things` inside `paint()`.
- Global names are short and shared. Check that a new name is free (`near` once broke the app).
- In tests, a fixed clock comes from patching `Date` (see `page()` in `tests/test_app.py`).

## How the owner likes to work

Short, direct answers: what changed and how it behaves now, in plain words, no code talk unless asked. Many small requests in a row, often while you are still working: do them all, then report them together. Never suggest a paid tier as a solution. His taste: cute, calm, soft, pixel art. Sounds must be quiet and low. Details in `docs/DECISIONS.md`.
