# Designs

Open `index.html` here (through a local server or on the live site under `docs/designs/`) to see all options side by side, by day and at night.

| Set | Files | State |
| --- | --- | --- |
| Christmas tree | `img/tree-window, -corner, -mantel, -front` | corner chosen, in the app |
| House colors | `img/palette-*` | all but forest are in the app, blush is the standard |
| Fully drawn | `img/painted-*`, `painted/scene.html` (call `render(true)` for night, `render(false)` for day: a PNG data URL) | rejected: too different |
| Finer pixels on some things | `prototypes/soft-texture.html`, `prototypes/dense.html?k=2` to `4` | soft-texture chosen, in the app |
| Christmas tree, second round | `prototypes/trees.html?tree=a` to `d` | none: a (full fir) was in version 50, then replaced by a simpler tree |
| Christmas tree, third round | `img/trees-simple.webp`, `prototypes/trees-simple.html?tree=1` to `6` | 3 (puffy) chosen, in the app |
| More detailed pets | `img/pets-detail.webp`, `prototypes/pets.html?pets=1` to `4` | 1 chosen, in the app; 2 was tried: too baby like |
| More detail, still pixels | `img/look-0..3`, `prototypes/detail-looks.html?look=a`, `b`, `c` | open |
| View outside the window | `prototypes/window-view.html?view=a` to `d` | a (same garden, finer) chosen, in the app with the tree on the right |
| House colors at night, and four new sets (peach, berry, evening sky, sage) | `prototypes/house-nights.json`: `N` is [wall, floor, rug, window frame] for nights 1 and 2 | night 2 chosen, in the app; new sets not chosen |
| Growing up: puppy, young, mature (sitting pose only) | `prototypes/ages.html?age=0` to `2` | chosen, in the app in every pose |
| Music for the ride in the sky (magic show) | `prototypes/sky-music.html`: moonlit waltz, over the moon, lullaby of stars, starlight journey; then, leaning to 2, two grand ones: over the moon grand, moonrise | 5 chosen, in the app |
| Music for the dance party | `prototypes/party-music.html`: disco, beach house, latin, arcade pop, funk; trance, asked for after those: skyline, midnight glow, space voyage | 6 Skyline chosen, in the app |
| Fluffy rug | `img/rug-1..4`, `prototypes/rugs.html?rug=a`, `b`, `c`, `d` | 2 Cloud chosen, in the shop |

The prototypes are copies of the app (detail looks from version 29, rugs from version 32) with the new drawing added. They keep their own save, `pixelpet.prototype`, and never touch the real pet. To use one, move its drawing code into the current `index.html`; do not copy the whole file back.

In `detail-looks.html` the new code is `LOOK`, `rich()`, `stage()` and the parts behind `TEX` (texture), `LIT` (light) and `FINE` (half size pixels). In `rugs.html` it is `RUG`, `pile()` and one line in `paint()`.

`../reference/` has pictures of the app as it is now (version 47): rooms and holidays, house colors, every animal in every pose, Settings.
