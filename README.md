# Pixel Pet

A small virtual pet for the phone's Home Screen. One page, no build step, no dependencies, works offline.

- `index.html`: the whole app (art, rules, animation, sound)
- `manifest.webmanifest`, `icon-*.png`: what makes it installable
- `sw.js`: offline support

## Install on iPhone

Open the GitHub Pages address in Safari, tap Share, then Add to Home Screen.

## How he works

| Action | Goes up | Goes down | Too much |
| --- | --- | --- | --- |
| Feed | Food, weight | Clean, Energy | Tummy ache, loses health |
| Throw the toy | Fun | Clean, Energy, Food, weight | Worn out, loses health |
| Exercise, on his own when smart | | Energy, Food, Clean, Health, weight | He skips it when one of them is low |
| Friend | Fun, a little Smarts | Energy, Food and Clean, slowly | |
| Study | Smarts | Fun, Energy, Food | Not when he is worn out |
| Wash | Clean, clears poop | Fun | |
| Sleep | Energy | Fun, and the rest at half speed | |
| Heal | Health | Fun | |

Energy lasts about 30 throws of the toy, half an hour with a friend, or 10 hours of doing nothing. A full nap takes about 8 minutes. Smarts drop by a mark in about 3½ minutes while the app is open. Health drops slowly all the time, and by a mark in 20 minutes for each of hungry, dirty and sleepy. Only Heal brings it back. Play and study are too much only after about 16 times in a row.

Dust bunnies turn up on the floor, one in 6 to 12 minutes and 5 at most when he is smart, one in 2 to 4 minutes and up to 9 when he is not. A meal brings the next one 3 minutes sooner, a throw of the toy 1 minute, and with a friend over they come 3 times as fast. A smart pet sweeps up one of them and then leaves it for 10 minutes, a half smart one for 20, a slow one does nothing. The rest is for you. When he is bored he pushes one around with his paw, which gives no Fun. A tap removes one.

He poops about 6 minutes after a meal, and without one every 14 to 22 minutes while the app is open. While it is closed he goes every 2 to 3.5 hours, at night every 3 to 4.5, and dust gathers as well, so there is always something to clean when you come back: up to 3 poops and 3 to 5 dust bunnies. From 10 pm to 7 am he sleeps and his needs barely fall. While the app is closed by day they fall at half speed.

The room follows the real sky: the app works out the height of the sun for the main city of the phone's time zone, with no location permission and no network. With "Use my location" on in Settings it uses the real place, rounded to 2 decimals and kept on the device. When it is dark the floor lamp and the string lights go on. Tap the lamp to switch it by hand. The Christmas tree stands there from December 1 to January 6 (`SPOTS` has the places it can stand). The fireplace burns in the dark and when it is below 12 °C outside. Tap it to light it or put it out. The candle works the same way. Both go out while he is at school, unless you tap them, and light again when he is back.

The window can show the real weather, from [Open-Meteo](https://open-meteo.com/) (no key; it gets the coordinates). With no network it shows a fair sky. Tap the window for the next weather on the list.

By default the game has its own weather, which changes every 7 minutes: rain with some thunder, wind, clouds, clear skies and, in the cold months, snow. Settings can follow the real weather instead, or keep one kind. Rain, wind, thunder and the fire have soft sounds, made in the code.

The cat is saved in the browser's own storage on the device. Deleting the app deletes the cat.

## Run it locally

    python3 -m http.server

## Animals

Cat, dog, horse, bear, bunny or cow, picked in Settings. They are in `PETS` in `index.html` and share the poses, so a new one needs a head, tails and colors. Each has its own toy, and all of them walk on two feet. The stats stay when the animal changes.

## House colors

`HOMES` in `index.html` holds the looks of the house. They are picked in Settings; the standard is blush.

## Smarts

Study sends him to school: he puts on his backpack, leaves by the left and stays until his Smarts are full, a mark a minute (`SCHOOL`), or until you tap Home. Smarts fade by a mark in about 3½ minutes while the app is open, and much more slowly while it is closed. It shows: a smart pet runs to where the toy lands and brings it back, leaves no crumbs, poops far from his bed, waves before he goes, and looks out of the window and at the things in his room more often. Below 1.8 he is slow: he misses throws, makes a mess, gives no warning and may go next to his bed.

## Friends

The Friend button invites another animal, which comes in from the left. They talk, toss the toy, play tag, sing and rest together by themselves. The button then says Bye: they say goodbye, or, if yours is asleep, the friend slips out. A friend goes home when the app has been closed for half an hour.

## Holidays

By date, or picked in Settings: Christmas (December 1 to January 6), New Year's (December 31 and January 1, fireworks in the dark), Valentine's Day (February 10 to 14, with roses, balloons and chocolates), Easter (9 days before Easter Sunday to the Monday after, with an egg hunt), Fourth of July (US only, fireworks), Halloween (October 15 to 31). They are in `HOLIDAYS` in `index.html`.

## For whoever works on it

`CLAUDE.md` has the rules and traps, `docs/SPEC.md` how everything works with all numbers, `docs/DECISIONS.md` what was chosen and what is open, `docs/designs/` every design option. Check a change with `python3 tests/test_app.py`.

## Release

Raise `VERSION` in `index.html` and `CACHE` in `sw.js`, then push to `main`.
