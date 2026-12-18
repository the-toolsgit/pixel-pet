# Pixel Pet: the full specification (version 68)

The code in `index.html` is the truth. This says what it does and why, so that it can be changed safely or built again.

## 1. The app

- Files: `index.html` (everything), `sw.js`, `manifest.webmanifest`, `icon-180.png`, `icon-192.png`, `icon-512.png`.
- Installed with Safari, Share, Add to Home Screen. Standalone, portrait, colors `#FADCE0`. Status bar style `default`, `viewport-fit=cover`, no zoom, no text selection.
- A phone does not let a web app lock its rotation, so on a phone held sideways (`pointer: coarse`, shorter side under 600) the app turns itself back with a CSS transform (`upright()`, class `turned`). Touch positions are turned too.
- **Offline and updates:** `sw.js` answers from the network first (`cache: "no-cache"`), after 2.5 s or without a network from its cache. A new `CACHE` name installs the new version, removes only our own old caches (other apps share the github.io address), and the page saves and reloads once on `controllerchange`. It looks for an update each time the app is opened again. Registered only on `*.github.io` and `localhost`.
- **Save:** the object `s` as JSON in `localStorage["pixelpet.v1"]`, every 5 s, after each action, and when the app is hidden.

| Field of `s` | Meaning |
| --- | --- |
| `born`, `at`, `touch` | first start; last moment lived through; last time the owner touched anything |
| `v` | the six needs, 0 to 5: `food, fun, study, rest, clean, health` |
| `fat` | 0 to 5 |
| `ill` | what made him sick: `food`, `fun` or `study` |
| `asleep`, `school` | `school = {from, until, fire, candle, lamp}`; `until` is `OUT` (7e15) while he is there, 9e15 on his way |
| `poops`, `due`, `poopAt` | `[x 0..1, y 0..1]` on the floor; times of those to come; next one without a meal |
| `dust`, `dustAt`, `sweptAt` | `[x, floor 0..1, phase]`; time of the next; when he last swept one |
| `litter`, `show`, `seen` | what a party left on the floor; the show that is paid for and not over; who went by the window lately |
| `owned` | keys of the things from the shop that he has (absent: none) |
| `crumbs`, `strain` | crumbs by the bowl; throws in a row |
| `singedAt`, `ajar` | when he last burned his paw; is the window open |
| `pet`, `home`, `deco`, `wx`, `place`, `beeps`, `air` | settings (absent means the standard) |
| `friend`, `nextPal`, `lastPal`, `lastVisit`, `lamp`, `fire`, `candle`, `sky` | visitor; lights switched by hand, each good until the next change of day and night; last weather answer |

## 2. The screen

- Canvas `#room` fills everything above the buttons. Art pixels: 76 wide (`W`), height `H` follows the phone, the floor starts at 56% (`horizon`). Device pixel ratio up to 3, no smoothing.
- Top left: one word in 34 px bold (mood, or a short message for 2.2 s). Under it 5 small pixel marks for the need that matters now; for Fun they take the shape of the pet's toy. Top right: `Day 3, 9 lb` (kg outside the US), and under it `Fun 2 of 5`, or `Full in 2:15`, `Napping`, `Until morning`.
- Buttons: Feed, Study, Sleep, Wash, Heal, Friend. Each is a disc with a pixel icon and a ring that shows its need. The one that he needs most nudges up and down, with a bold label. After an action small arrows rise over every ring that changed. Labels change: Wake, Home, Bye. Friend shows the head of the animal that will come. Heal is dim when health is full.
- Three lines at the bottom right of the room (`#gear`) open the **menu**: Shop and Settings, each a sheet with a way back (`SHEETS`, `openSheet`).
- **Shop** (`GOODS`, `showShop`): "For sale" with a Get button, and "Already yours" in green with a check mark. What he has is in `s.owned`; a thing may be used or shown only when `owns(key)`. For now everything is free: a tap on a card gets it, and a tap on one under "Already yours" puts it back (both only while the app is in development). Later coins, bought through the App Store.

| Thing | Where | What it adds |
| --- | --- | --- |
| Weights | cabinet | he trains (`training`) |
| Books | two shelves right of the window, which moves left to x 38 | he reads, friends read stories |
| Floor lamp | x 37 | light; a tap switches it |
| Curtains | window | they sway a little when it is open |
| Rubber duck, Toy car | cabinet (`TOYS`, `out`) | `toying`: he squeaks the duck, runs after the car |
| Radio | cabinet (`radio`, `switchRadio`, `music`; `SONGS`, `groove`: city pop, house and future funk at 111 beats a minute, with drums, bass, chords and a lead) | plays only after a tap, until the next tap; then he dances. With a friend the pets switch it on to sing, and it goes off after 30 s |
| Painting | over the fireplace | |
| Roomba | dock by the wall on the right | `bot`, `botStep`: cleans all poop, dust bunnies and spilled food at a tap, or by itself 5 to 25 s after there is a poop, spilled food or 2 dust bunnies; also while the app is closed (about 20 minutes after). A soft hum while it works |
| Big bed (`bedOf`), Cloud rug (`pile`) | replace the plain ones | in bed his feet are behind the front of the ring |
| String lights | over the top | warm white, in the colors of a holiday; without them there are none, also on holidays |
| Broom | leans at the right of the fireplace | he sweeps (`sweeping`, `dusting`): he fetches it and puts it back; a tap does the same |
| Headphones | top of the cabinet, left | `listening`: he sways with notes over his head, without a sound |
| Phone | top of the cabinet, right | `phoning`, in turns: video calls (`ringing`: a friend on a big screen), calls, and pictures of himself (`snapshot`, shown as a little photo). With a friend: pictures of the two (`SCENES.photo`) and video calls to a third friend (`SCENES.ring`) |
| TV | far left, a bit out of the picture, seen from the side, foot at `floorY(.82)` | `watching`: he switches it on, sits in front of it, his face turned to it (`aside`, `turnFace`), and reacts to what is on (`CHANNELS`: cartoon, nature, spooky, romance), which colors the light (`tvBeam`, `tvGlow`) and makes the sounds (`tvSound`: mumbled voices, jingles, boings, birds, creaks, slow piano; slider Beeps and voices); Smarts fall by half a mark in that time; after 2 minutes (`TVTIME`, a new program every 30 s) he switches it off, and by himself not on again for 3 minutes. A tap switches it on or off; while it is on he goes back to it. Friends watch too (`SCENES.watch`). Off in his sleep; gone while the chef is here. Nothing hides behind it: pets keep to the right of it (`go`), friends come and go in front (`doorY`), the ball and the toys bounce off (`tvWall`), and the ball starts in front of it |
| Blanket | on the bed | covers him when he lies in bed (`cover`, `tucked`) |

  **Experiences** are bought each time and happen right away. **Chef dinner** (`s.chef`, `dining`, `dinner`, `dinnerThings`): 40 seconds, all on one clock (`cues` and the times in `dining`): 0 a chef rolls in with a cart, 2.6 the bed goes, 3.7 tuxedo, 5.4 table and chair, 5.6 chopping, 10 the pan, 14.6 a big flame, 18.6 the dish under a cover, 19.6 it opens, 20 to 26 salmon, 27 to 31 strawberry cake, 32 cleaning, 35 the table goes, 37 goodbye, 38 the bed is back. Then he walks to bed and lies there belly up (pose `belly`) for 20 seconds. Food full, Fun +1.5. Buttons and taps do not interrupt it; if the app closes it starts again. Not while he is sick, at school or with a friend. The chef is a bear, or a dog if my pet is a bear. Clothes: `dress` (`wear`: `tux`, `chef`).

  **Three more shows** (`SHOWS`, `s.show`, `theater`, `acting`, `STING`), with the same rules as the chef: at once, never interrupted, again from the start if the app closes.
  - **Magic show**, 102 s (the script has 74, played `CALM` times slower; `when` and `then` turn the old times of the tricks into the new ones): a cat (or a dog) in a cape appears in smoke, to a mysterious little waltz (`WALTZ`, `trickSong`, in D minor, celesta, violins, harp, piano); at once the bed and the TV float up and vanish; flowers from the wand, endless scarves, a bunny and doves out of the hat, flying cards; my pet asks for more, goes into the box, is gone, looks out of the hat, floats and laughs. The last trick: a round opening grows out of the room (`nightSky`, `d.sky`, class `sky` for the colors of the words and buttons) and they fly fast on a cloud through the clouds of the night, past a huge moon, shimmering northern lights, ten fireworks (`FIREWORKS`, three big ones at the climax) and a bird of stars, to "Over the moon, grand" (`SKYSONG`, `skySong`, `grandHall`); he catches a star at the climax and takes it home. The magician waves goodbye and is gone in a puff of smoke; bed and TV float back. Then he tries a trick himself. Fun +2.
  - **Spa day**, 72 s (52 in the script): a bunny (or a cat) with a trolley; tub, shower, scrub with foam, rinse, towel, blow-dry until he is a ball of fluff (`fluff`: tufts that grow out of his own outline, `furEdge`), mask with cucumbers (`wearExtras`), mirror and a bow. Clean full, Fun +1, Health +0.5.
  - **Dance party**, 116 s: the five other animals come in and say hi; disco ball, lights, speakers and a song of its own, "Skyline", uplifting trance at 136 beats a minute (`SKYLINE`, `tranceBand`, `partySong`; `PLAN` puts its parts in the order of the party: the dreamy break when the aliens land, the drop at 40.8 s when all jump, the theme for the common steps, the drop again for the conga; the dancing counts in `PBEAT`); everybody dances his own way; at 26 s three small aliens beam in, at 33 s three raccoons roll in with their trash can (`drawGuest`, `drawCan`); all twelve dance, then the same steps on the beat (`DANCE`), a conga, confetti, laughter, goodbye. They leave 12 things behind (`s.litter`: [x, floor, what], `JUNK`) and crumbs; he sighs and cleans up (`tidying`, 3 or 4 at a time, with the broom if he has one). A tap, the roomba and Wash clear it too. Fun +2.5, Energy -0.8, Clean -0.5.

  **Cabinet** (`STORE`, `cabX`, `slotAt`, `fetchIt`, `putAway`): open, under the window, there as soon as he has one of the four things in it. By himself (about 1 in 10 of the things he does for the toys, as often for the weights) or when you tap a thing, he goes there, takes it, uses it and puts it back. If he is called away, a toy stays on the floor until the next time; headphones, phone and weights he lays beside him (`left`) and brings back himself as soon as he is free (not while a friend is here). A friend waits until he is done (`busy`).

  Drawn by `WARES` / `ware` / `show` in small pixels, for day and night. Without the thing he never does what goes with it. He sweeps with the broom, plays with his own toy and goes to school as before.
- A tap within 10 pixels of a dust bunny takes it away, before the pets, unless the toy or a poop is nearer.
- Font: `ui-rounded, "SF Pro Rounded", system-ui`.

## 3. Needs and time (`NEED`, `pass`, `catchUp`)

`pass(ms, now, away)` moves time on. Open: every frame. Closed: `catchUp()` runs it minute by minute, at most 4 days.

| Need (button) | One of 5 marks lasts, app open | While the app is closed |
| --- | --- | --- |
| Food (Feed) | 39 min (45 until version 96) | half speed |
| Fun (Friend) | 5 min | x 0.025 |
| Smarts (Study) | 3.6 min | x 0.03 |
| Energy (Sleep) | 2.5 h | half speed |
| Clean (Wash) | 75 min | half speed |
| Health (Heal) | see below | x 0.1 |

- **Night** is 22:00 to 7:00. He falls asleep by himself after 10 minutes without a touch, and needs run at x 0.12. A nap by day runs at x 0.5. Sleep gives 36 marks of Energy an hour (a full nap is 8 minutes) and costs 0.3 Fun a mark. By day he wakes when Energy is full.
- **Health** falls by 0.8 a mark-hour always, plus 3 an hour for each of: Food 2 or less, Clean 2 or less or poop on the floor, Energy 2 or less while awake. (While closed, dirt does not count.) Poop together with 2 or more dust bunnies takes 1.5 an hour more (half of that while closed). Plus 1/0.75 an hour when Food or Clean is 0, and 1 an hour when very fat (`fat` 4 or more). Only Heal raises it. Sick is 2 or less.
- **Moods** in this order: At school, Asleep, sick (`Tummy ache`, `Worn out`, `Sick`), Starving or Hungry (Food 2 or less), Sleepy (Energy 1 or less), Pooped, Dirty (Clean 1 or less), `Playing` (Fun 2 or less with a friend), `Let's play!` (Fun 2 or less), Bored (Fun under 0.6), Puzzled (Smarts 1 or less), Chubby (`fat` 3 or more), Happy (no need under 2.2, average over 3, health over 3), Fine.
- **Smart** (`clever()`) is Smarts 3.2 or more, **slow** (`slow()`) under 1.8.

### What each button does

| Button | Effect |
| --- | --- |
| Feed | Food +1, Clean -0.3, Energy -0.1, fat +0.4. With Food over 4.4: "Too full", Health -1, fat +1. Poop in 6 minutes |
| Study | He takes his backpack and leaves by the left. A mark of Smarts a minute until full or until Home; each mark costs Energy 0.2, Food 0.12, Fun 0.35. A visitor leaves first. Not when sick ("Too sick"), Energy under 0.4 ("Too tired") or full ("Knows it all") |
| Sleep / Wake | See above. "Not tired" when Energy is nearly full by day |
| Wash | Clean +2.5, all poop and crumbs gone, Fun -0.5. Dust bunnies stay |
| Heal | Health +3, Fun -0.5 |
| Friend / Bye | Another animal visits, see 7 |

Throwing the toy: when he catches it Fun +0.12 to 0.2 (more when smart), Energy -0.16, Clean -0.08, Food -0.08, fat -0.15. More than 16 in a row (one is forgiven every 45 s): "Too much", Health -1. Petting: Fun +0.02 below 4.

Weight shown: the animal's own weight x (1 + 0.22 x fat). With fat 3 or more he is drawn round and walks slower.

### Poop and dust bunnies

- **Poop:** 6 minutes after a meal, and without one every 14 to 22 minutes (open), 2 to 3.5 hours (closed), 3 to 4.5 hours (asleep at night). While nobody is there it stops at 3; 5 is the most. A smart pet goes to a far corner and waves "Gotta go!" first; a slow one gives no warning and may go by his bed. On the floor it has flies. Tap it: Clean +0.75.
- **Dust bunnies:** small gray balls of fluff with ears and eyes that blink and hop, anywhere on the floor except the bed, the bowl, the gear and each other. One every 6 to 12 minutes open, 45 to 80 closed, 110 to 170 asleep; all times x 0.55 when half smart and x 0.3 when slow. At most 5, 7 or 9; unattended 3, 4 or 5. A meal brings the next 3 minutes nearer, a catch 1 minute, a visitor makes them come 3 times as fast. Each takes Clean -0.2 an hour. Tap: "Poof!", Clean +0.12.
- Only a smart pet sweeps dust bunnies, only when there are **4 or more**, and then only **one**. He does it in about 2 of 5 spells of 5 minutes (`willDust`) and at most every 10 minutes, so sometimes more gather first.

## 4. What he does by himself (`idle`)

In this order: school, sleep, poop; crying when unhappy (tears, broken hearts, a bubble with what he needs); lying ill; begging at the bowl; yawning; showing love when happy (comes to the front, closed happy eyes, hearts over his head); with Fun 2 or less pushing a dust bunny with his paw, with a plain or sad face and no gain; with Fun 3 or less bringing his toy and asking with a bubble, every 22 to 50 s. Otherwise one at random: walk, sit, lie, groom, look about, run, play with the toy, dance, lie by the fire, visit the things in the room, look out of the window (these two more often when smart), bat at the Christmas tree, look for eggs. Nothing long is started while Fun is 2 or less.

Only when smart: **exercise** (a pair of blue dumbbells, 3 sets in a mixed order: press, curls, punch; each set costs Energy 0.12, Food 0.1, Clean 0.1, Health 0.06 and a little fat; not when one of them is 2.4 or less), **reading** (glasses, a book, pages turn, by the fire if it burns; Smarts +0.25), **sweeping** (crumbs first).

Dance: 8 beats each of step, sway, hips and roll, in a mixed order, feet on the floor, one slow turn halfway, tune once.

Only when not smart (Smarts under 3.2) and the fire burns: he **reaches for the fire** (`singed`), burns his paw, says "Ouch!" and cries: Health -0.25. At most every 10 minutes, and not with Health 2.6 or less. If the fire is put out in time nothing happens.

Smart also shows in: running to where the toy will land and bringing it back, no crumbs, where he poops, curiosity. Slow: misses throws, "?" bubbles, crumbs.

## 5. Looks

- Art is strings of letters turned into canvases by `sprite(rows, colors)`; `twin` mirrors half a picture. `petPic(kind, pose, eyes, mouth, tail, dirty, fat, pack)` builds an animal from head, body and tail as a grid of letters, with a cache, and `richPet` paints it in the same big pixels: three flat tones of fur in broad areas, a dark outline, more stripes on the cat, a patch over the dog's eye, then eyes of 2 by 3 pixels, nose, mouth and blush (`IRIS`, `NOSES`, `CHEEKS`). `PL` picks the look: 1 is in use. 2 (half size pixels with round corners, `rounder`, `lineOf`, shiny eyes, whiskers) was tried and turned down. Never light and shade along the edges (embossed). Poses: `sit`, `loaf`, `walk0/1` (on two feet), `eat0/1`, `wave0/1`, `back`. Eyes: open, side, down, blink, joy, shut, sad, cry. Mouths: smile, calm, sad, open. Arms for lifting and dancing are separate tiny stubs (`armPic`): down, to the side, up.
- **Growing up** (`AGE`, `growUp`, `grownPic`, `BODIES`, `UPRIGHT`, `BIGTAIL`, `LIFT`): a puppy until day 6, young from day 7, mature from day 21, by the day count at the top right; a friend has the same age. Young: longer legs, 3 pixels taller. Mature: 5 taller, broad chest, no pink cheeks, and each animal its own: long ears, full cheeks, mane, horns and a bell. Hats, glasses, bubbles and tools move up with `rise()`.
- **Animals** (`PETS`): cat (ball, 9 lb), dog (bone, 18), horse (horseshoe, 60), bear (honey pot, 45), bunny (carrot, 4), cow (bell, 80). Each has its own colors, voice and toy.
- **Room:** brick fireplace left with a small clock (real time), plant and candle on the mantel; floor lamp; window; string lights over the top; oval rug; bed at x 51, floor 0.28; bowl at x 66, floor 0.62.
- **Finer pixels** (`dense`, `bake`, `fine`, `DK` = 3): only the fireplace and what stands on the mantel, the toys and the holiday decorations (string lights only on holidays) are drawn in pixels of a third of the size, with texture. The animals, dust bunnies, Christmas tree with its presents, bed, bowl, lamp, window and buttons keep the big pixels. `fine(sprite)` marks a sprite for it; `img.redo` replaces one by a picture drawn with `bake`.
- **The view** (`drawOutside`, `VIEW`, `PUFFS`): small pixels too. `VIEW` picks `garden` (now) or `lake` (tried in 61 and 62: snowy peaks, pine forest, lake that glitters and mirrors the moon, dock, fir on the left). The garden: lawn, bush on the left, fir on the right. The fir bends in the wind, round sun, crescent moon, puffy clouds, all tinted by the hour, the clouds and the snow (`lit`; pictures are kept in `VC`). At night six fireflies drift low over the grass, each glowing up and fading in its own time (not in rain, snow or strong wind), and now and then one of 34 stars flickers.
- **Soft light** (`stage`, `shade`, end of `paint`): soft shadows that lean away from the fire at night (none under the fireplace, only a thin line, else it seems to float), light from the window on the floor, darker corners, glowing tree balls, floating specks of dust. By day the wall and the floor are multiplied by a soft tint and everything by a very light one (`COZY`, `dusky`), with golden light below the window, so that it is a little dim and cozy.
- **House colors** (`HOMES`): Blush (standard), Mint, Log cabin, Beach house, Lavender, Sherbet. Each is a set of [day, night] pairs.
- **Day and night** follow the real sun: its height is worked out for the main city of the phone's time zone (`ZONES`), or the real place if "Use my location" is on (2 decimals, kept on the phone). Dark is below -3 degrees. In the dark lamp, candle, fire and string lights glow, and everything takes its night colors. **Evening and morning** (`dusk`): the room follows the sun: from 7 degrees (some 40 minutes before sunset) it gets darker little by little, to 40% of the night colors at sunset, with warm orange light over the room (pink in the morning, weaker under clouds); at -3 degrees it goes to 75%, with lamp and fire on, and at -6 it is night.
- The fire burns in the dark or when it is under 12 °C outside. Lamp, fire and candle can be tapped; that holds until day or night changes. While he is at school lamp, fire and candle are out, unless tapped, and come back when he does.

## 6. Weather (`SKIES`, `outside`)

Window kinds: Clear, Cloudy, Rainy (always with thunder now and then), Snowy, Windy. Standard is the game's own weather, a new draw every 7 minutes (rain 42%, snow 14, wind 14, cloud 12, clear 18; snow only in the cold months, else rain). Settings can take real weather from Open-Meteo (no key, asked every 20 minutes, gets only coordinates) or keep one kind. Tapping the window goes to the next kind. Swiping it up opens it: the lower half slides up by 30% of the window and stays (`s.ajar`) until it is swiped down. While it is open a breeze comes in (`drawBreeze`) in short gusts with a pause of 2 to 4 s: faint streaks that last under a second, and a leaf or two (snowflakes in snow) that fade out soon after they are in. It stays near the window, never as far as the fireplace. More and faster in wind. Sun and moon cross the window; sunrise and sunset are colored. Loud, near thunder makes him jump and hide.

**Who goes by** (`passer`, `startPasser`, `drawPasser`, `passerLight`, `SCORES`): only while he is at school or asleep (then the sounds are at 55%, and he sleeps on), the first 10 s after he leaves or falls asleep, then a new one every 30 s (version 94), 10 seconds each (version 92 added ten by day: snail and tortoise race, mail carrier and puppy, runaway kite, cat on a skateboard, butterfly and sneezing dog, goose with a baguette, pizza drone, leapfrogging frogs, bunny popping bubbles, rolling hedgehog; and ten by night: owl reading the paper, counted sheep, firefly disco, bat hanging upside down, waving shooting star, mouse with cheese, burglar tripping on the gnome, the moon yawning, lost robot, raccoons waltzing). Version 93: in the rain, 6 times in 10, one of five rain scenes (`RAINY`: puddle jumping under an umbrella, the umbrella flips inside out, lightning leaves him sooty and fluffed up, three friends under one umbrella, a duckling in a raincoat); four more ghosts by night (tag around the tree, the sheet blows off a kitten, a lantern and a lost teddy, a heart drawn in the mist on the glass). Every scene keeps what matters off the two bars of the window (across at 31 to 35, down at 33 to 36 in the small pixels of `drawPasser`): `aside` moves a whole scene to one side with its own sounds (slider Beeps and voices). The next one is always one of the third that has not been seen for the longest time (`nextPasser`; `s.seen` keeps the last 60, also when the app is closed). After sunset: a prowler with a sack (`sneak`), one whose flashlight sweeps into the room (`torch`), a head that comes up twice (`peek`), a tall and a small one who bump into each other (`duo`), a flying saucer (`ufo`), small aliens (`aliens`), friends (`friends`), raccoons with a trash can (`raccoons`), a shy ghost (`ghost`), a singer and a slipper (`singer`). By day: friends, a plane, ducks, a balloon and a bear, a squirrel, the ice cream truck, a pigeon. In season some are special (`SEASON`; about 1 in 8 when there is one kind, up to 1 in 4 with three, never the same within 5): Santa on December nights, a snowman in the snow; Halloween: witch, trick-or-treaters, skeleton; Valentine's Day: cupid, lovebirds, suitor; Easter: egg bunny, rolling egg (by date or by the holiday picked in Settings). Nobody tries to come in.

## 7. Friends (`visiting`, `SCENES`)

Another animal, never the same kind, comes in from the left. They greet, then by themselves talk in picture bubbles, toss the toy, play tag, rest together, sing or read a story, with pauses. **Story** (`story`, `TALES`, `drawTale`): side by side with one big picture book, they take turns to read a page aloud (five pages, the picture on the page is the one in the bubble) while the other listens; Smarts +0.12. With Fun 2 or less toss and tag come more often. Fun rises a mark a minute while he is there (half as fast if something is wrong); Energy, Food -8 and -4 an hour, Clean -4. If my pet is hungry, sleepy, dirty or sick they do not play: the friend sits by him, sad, with broken hearts. If mine sleeps, the friend rests too. **A filthy home** (`gross`: poop 2 each, dust bunny 1 each, crumbs 1, together 6 or more, with at least one poop): the friend says Eww, sits in the bottom left corner with a disgusted face and does not play; my pet is `Sad` and cries, and Fun falls a mark in 4 minutes until it is cleaned up. Bye: both wave. He goes home by himself when the app was closed for 30 minutes.

## 8. Holidays (`HOLIDAYS`)

By date, or one picked in Settings, or off. Each colors the string lights.

| Holiday | When | What |
| --- | --- | --- |
| Christmas | Dec 1 to Jan 6 | fir garland with warm lights and two stockings on the fireplace, a little tree (`FIR`, `drawTree`) on the mantel in place of the plant, two presents (`present`: a box with a lid, satin ribbon and bow, in small pixels) on the floor at the left of the hearth, colored string lights if he has them, Santa hat |
| New Year's | Dec 31, Jan 1 | tree, party hat, fireworks in the dark |
| Valentine's Day | Feb 10 to 14 | hearts on the mantel and in the window, roses, two balloons to tug, box of chocolates |
| Easter | 9 days before Easter Sunday to the Monday after (worked out each year) | eggs on the mantel, bunny ears (flowers for the bunny), basket with a chick, hunt for 6 eggs by tap or by him; they hide again after 45 s |
| Fourth of July | Jul 4, US phones only | colors, fireworks |
| Halloween | Oct 15 to 31 | pumpkins that say Boo, spider, bats, witch hat |

## 9. Sound (Web Audio, all made in code)

- Starts after the first touch. Two sliders in Settings, "Beeps and voices" (`s.beeps`) and "Rain, wind and fire" (`s.air`), standard 0.5; loudness is (v / 0.5) to the power 1.5.
- **Beeps:** square waves through a low pass at 900 Hz, peak gain 0.022. `deep()` lowers each tune by one factor so that its top note is 400 Hz or less.
- **Rain:** white noise, 250 to 900 Hz, gain 0.011. **Wind:** brown noise in a wide band at 300 to 560 Hz with slow gusts, gain 0.012. **Fire:** murmur under 240 Hz and tiny crackles. **Thunder:** ten kinds (`THUNDER`) dealt like cards, 20, 50, 10, 40 and 20 s apart, over and over (`CLAPS`), in rain (real weather: only when there really is a thunderstorm), 30% of them near. **Birds** (`BIRDS`, `chirp`): only with the window open, by day, without rain or strong wind. Four songs (finch, sparrow, trill, thrush) made of short bent notes between 2.2 and 4 kHz, each a little different, very quiet (gain 0.005 or less) and mostly echo, so that they sound far away; every 4 to 11 s, on the slider "Rain, wind and fire". Asleep: all at 60%.

## 10. Settings

Animal, house colors, holiday decorations (By date, Off, or one), weather (Game, Real, or one kind), two volume sliders, Use my location, then what it is really like outside with sunrise and sunset, and the version number.

**Sounds (version 95).** Every small sound (`play`) and the little tunes of the window events (`ding`) are a "bloop" (`bloop`): a round sine that slides up into its note and fades fast, with a little room. Chosen by the owner out of four (`docs/designs/sounds.html`, option D). Happy, love, thinking, sad, healed, sleepy and the tap have new lower notes with soft chords (`MOTIF`). The skeleton keeps his xylophone; the music of the shows is unchanged.

**Cooking for a friend (version 95).** Once a chef dinner was bought (`s.cooks`), one of the friend scenes is `cook`: my pet brings out the chef's cart (puff), puts on the chef's clothes, chops for 3 s, cooks in the pan for 4.4 s (the last second a big flame), brings the plate down in front of his friend, who eats it in 6 s, "Yum!", then he takes it all back and the cart goes. Only the friend eats; my pet gets Fun +.1. About 22 s. `kitchen` holds the cart and the plate; `drawCart` and `plateAt` are shared with the chef dinner.

**Version 96.** Spilled food: he always spills a little after eating: smart 1 or 2 bits close to the bowl, ordinary 4, slow 8 and farther around it (up to 28 kept). Food lasts 39 minutes a mark instead of 45 (a working day alone still leaves Health at 2.3, above sick).

**Movie night** (shop, `SHOWS.movie`, about 93 s): the bed and a popcorn machine (`drawCorn`) swap in, the TV shows even if not owned; my pet and four friends sit on their own blankets (`drawQuilt`, the friends bring theirs rolled up), popcorn buckets for all (`drawBucket`). 15 s a funny film with five gags (laughs, one "aww"); 44 s it turns scary: the window goes black with a turning spiral, ghosts and red eyes (`drawVortex`, `d.spook`), the room dims to 60% (`d.dim2`), the TV light grows (`d.glare`), they tremble, heartbeats, whispers, creaks, thunder twice, from 60 s the house shakes (`room.style.transform`); at 70 s the lights go out (`d.black`): screams, 2 s of "..." in shock, at 73.6 s the lights come back, the window is normal, and they laugh. At 80 s they say bye and go with their blankets, leaving a cup and popcorn each on the floor (`s.litter`); Fun +2.5, Energy -.5, Clean -.4. Then he tidies up a little, as after the party.

**Umbrellas in the window (version 96).** When it rains (`wet()`), in the window events that are not rain scenes already, 4 in 5 of the animals and figures hold an umbrella (`brolly`, `passer.umbs`), in five colors, darker at night. A pet's umbrella never goes higher than the crossbar of the window.

**Radio (version 97).** One song, "Late train" (`LATE`, `groove`, `voice2`): 122 beats a minute, Am9, Fmaj7, C, G6, two bars each; deep house kick, clap, hats and a rolling bass under a string bed, a plucked arpeggio and a piano tune; 6 loops of 8 bars (intro, groove, tune, tune, break with a build-up, tune), then again. He dances on its beat (`BEAT`).

Version 97 also: during the scary part of Movie night a green light pulses out of the fireplace; the sound of the fire is silent during the chef dinner and every show, even when the fire burns.

**Version 98.** The magician, the spa helper and the chef are 1.3 times as big as my pet (`big`, also in `paw` and the speech bubble). In the magic show a drum roll (`drumRoll`) starts as the waltz fades: snare and timpani swell for 4.7 s with a rising cymbal, then a crash and a deep boom as the sky opens. The caught star lands on the middle of his top hat (`hatTop`) and pulses bigger and smaller in rainbow colors (`caughtStar`, `hueRGB`), in the sky and at home.

**Version 99.** Movie night hides the bowl, its crumbs and the toy (`dinner.tidy`) with a puff and brings them back at the end. The fire goes out during the scary film and lights again after. The fire's sound fades out over about 4 s when any show or the chef dinner starts (`hush2`); after the movie it fades back in as the friends walk out.


**Version 100.** Dance party: 111 s (5 less: the raccoons, the aliens and the end come while the friends are leaving). From 58 s balloons come down from the ceiling and stay on the floor, more from 85 s; a build-up from 88.6 s (rising noise, a snare roll that speeds up, a rising tone) into a crash at 93.2; much more confetti in the finale; from 84 s up to 12 colored lights; the disco ball throws 110 dots of light over the walls, the floor and the furniture. **Laptop** (shop): he sits on his bed with the laptop on his lap (seen from the back of the screen, a yellow banana on it, its light on his face) and types for 40 to 70 s in bursts of 3 to 9 s. The keys sound like the owner's typing video (two minutes from 19:00, kept as the time and strength of each tap, `KEYTAPS`), 30% slower, soft and with little bass (option V3 of docs/designs/asmr.html): a click, a low knock, the key bottoming out, the case ringing (`keyTap`, `typingSound`). Smarts +.12, Fun +.1. The bowl and the toy disappear in a puff for the party and come back with the bed.

**Version 101.** The room goes on under the buttons: the canvas is taller than the stage by the height of the bar (`EX`, CSS `--navh`), the floor is painted down to the bottom, and the bar has no background, so the buttons float on the room and every light, shadow and blackout of a show covers the whole screen. The top band (page background and theme color) is darkened the same way while a show darkens the room (`veil`). `H` stays the height above the buttons, so nobody walks behind them.

**Version 102.** Five famous paintings with the pets, each sold on its own in the shop (`PAINT`, `painting`, goods `p_supper`, `p_mona`, `p_starry`, `p_scream`, `p_gothic`): The last supper (seven pets behind the white table, my pet in the middle in red and blue), Mona Lisa (the cat with long dark hair), The starry night (a bear on the hill), The scream (the bunny on the bridge), American gothic (a bear with round glasses and a pitchfork, a cow, the farmhouse). Drawn with simple heads (`head`) and bold shapes, so they read at a glance. One hangs over the fireplace: the last one bought (`s.hang`); a tap on it hangs the next one he owns, the sunset painting included. Options in docs/designs/paintings.png. The laptop lies closed on top of the cabinet, between the headphones and the phone; he fetches it from there and puts it back. The phone is black, with a banana on its back like the laptop; on the cabinet it stands showing its back. The headphones on the cabinet are smaller (.38).

**Version 103.** The banana logo on the laptop lid, on the closed laptop and on the back of the phone is option A of docs/designs/banana.png (a tilted banana with its stem up on the right), drawn smooth at the screen's own resolution (`banana`).

**Version 106.** A tap on the closed laptop on the cabinet starts it, like the phone. The headphones are no longer in the shop; a save that had them loses them on load (`listening` stays in the code for now, never chosen).

**Version 107.** Dance party song: the owner's own "Wistful Release" (made with Suno), cut to 93.5 s on the beat (134.6 beats a minute) and kept in the page as `PSONG` (AAC 80 kb/s, data URL; the cut is docs/designs/party-song-cut.m4a). `partySong` decodes it once (`PTRACK`) and plays it from 9 s, in step with the party clock (`gig.zero`, restarted if more than .15 s off), at .08 × loudness. The party lasts 108.9 s: its old times are moved onto the song by `PWARP`/`pwarp` (the first drop on "Jump!" at 39.8 s, the same steps for all at 54.1, the build-up with the conga at 68.4, the big drop with the finale at 82.7, the last hit at goodbye 96.9); the dance beat follows the song (`beatOf`). Skyline, `tranceBand`, the riser and the crash are gone from the party. The banana logo is now one flat shape, like a computer maker's apple (`BANANA`, `banana(x, y, height, alpha, color)`): light on the laptop lid (4.6 tall), gray on the black phone (3 tall); none on the closed laptop. The closed laptop sits on the left of the cabinet top (`cabX() + 6.2`). The phone stands in a white charging stand (`cradle`); when it is taken, the stand shows its back, its plug and a small green light. He uses the laptop as long as he watches TV (`TVTIME`, 2 minutes).

**Version 108.** The window events have their sound again (a comment put in the middle of the line in version 96 had switched it off; the passers test now checks it). Cooking for a friend is on for pets born before version 95 (`s.cooks108`), and comes twice as often. With a friend: `magic` (after a magic show, `s.tricks`, about 18 s: top hat, stars rain on the friend, hearts out of thin air, the friend floats) and `mask` (after a spa day, `s.masks`, about 15 s: both in a face mask and towel, relaxing, also when tired); pets born before 108 have both. While the app is open Food, Clean and Health go down 1.25 times faster (`BRISK`; away as before). A friend fills Fun by 1 mark in 1.5 minutes (was 1), so visits last longer. The menu, shop and settings close with a swipe down from their top. The typing sound's case rings less than half as long, with quiet high modes, and its lowpass is at 2300 Hz.

**Version 109.** The laptop is carried closed, upright by his side, its lid with the banana toward us.

**Version 110.** The laptop is carried closed and on its side: we see its edge. All sounds were measured (the loudest 0.4 s of each, rendered offline) and brought near the same loudness, about -38 dB: `LEVEL` multiplies the pet's tunes, the stings, the window events and the TV channels; the typing is at .62, the radio .082, the party song .037, the magic waltz .156. The window events are softer still, being outside: × .4 with the window shut, × .7 with it open (`s.ajar`).

**Version 111.** The confetti at the party comes with a rush of air, the owner's choices B and D of docs/designs/confetti.html, by turns (`whoosh1` rising, `whoosh2` a wide sweep from left to right; `air2`, `d.puffs`), in place of the short bang.

Also in version 111: the rushes of air in the window events (`hush`) are 4 times softer (`airK` = .25 while a window event plays).

**Version 112.** A new experience, **Birthday party** (`SHOWS.bday`, 139 s), my pet's: the bed, the TV, the bowl and the toy go; a long table (`longTable`) with place mats, plates, silverware, confetti and balloons; the radio's song softly (`dinner.tune`, even without a radio). Two friends with wishes, hugs and gifts (`giftBox`), small talk, three more, they sit (my pet in the middle) and eat. 56 s: lights in the window, three aliens fly in with a huge cake (`bigCake`), everybody sings the birthday song (`BIRTHDAY`, `birthdaySong`). 81.5 s the cake opens: a point of light, white, then slowly all colors, then fast, then white over everything (`d.orb`, `d.white`). 97 s: on another planet (`alienWorld`: purple sky, stars, northern lights, a ringed planet, a small one, moons, violet ground with craters and crystals), the pets where they were. The alien who stayed comes to the middle, "Oops!", another light, home at 117 s; laughter, goodbyes. It leaves a little planet.
**Keepsakes** ("snippets"): `KEEPS`, `s.keeps`, `keep()`: a top hat (magic show), a cookbook (chef dinner), a disco ball (dance party), a cucumber (spa day), a scary doll (movie night), a little planet (birthday). Pets born before version 112 have the first five. **The drawer** (option D of docs/designs/drawer.png): low on the screen between the TV and the menu, only its handle at the left; a tap or a swipe right opens it, a swipe left or a tap outside closes it (`drawer`, `drawDrawer`, `onHandle`); empty cubbies show a faint label. **The little planet with a friend** (`SCENES.planet`, about 12 s): my pet twists it and the window shows the other planet (`galaxy`); they stare.

**Version 113.** He also gets calls: 2 in 7 of his phone moments are incoming (`phoning("incoming")`): the phone shakes on its stand, rings every 1.4 s and sends little waves (`buzz`), he says "!", runs to it and answers, a call or a video call.

**Version 114.** Birthday party now 116.4 s: the five friends come in together at 4 s, one chorus of "Happy birthday!", one big hug, five gifts at once; the times after that are version 112's minus 22.6 s (`old(n)`, `d.o`). Seats on both sides of the table: my pet and two friends behind it (17, 38, 59 at .56), two in front facing in (15 and 57 at .79), one at the end (70, .8). The cake comes with a fanfare, a crowd cheer and a whoosh; the birthday song is louder, sung by two voices and one an octave lower. The light comes out of the cake and rises to the middle of the room (82.5–86.5 old time), with a whoosh and a 12 s build-up (`STING.lift`) to the white flash, `land` on arrival and `lift2` on the way back. The other planet has a town (`alienTown`, `townie`, `hovercar`, `TOWNCARS`): buildings with lit windows, cars flying and driving by, a café with a barista, an alien drinking coffee, one pushing a stroller, one walking a little pet, one waving; sounds `city` (hum and slow chords), `zoom` per passing car, `chat`, `sip`, `coo`, `honk`, and the friends react.

**Version 115.** Birthday party 105.4 s: the song is only its first six notes, and the long build-up (`STING.lift`, 19.4 s) starts with it and runs to the white flash; times after the song are 11 s earlier (`old(n)`). Seats face each other: my pet and two friends behind the table (17, 38, 59), two in front seen from behind (pose `back`, at 22 and 54, .86, so the far faces show), one at the end; on the planet the near ones turn round. The aliens are in `d.actors` (hidden, drawn by `drawGuest`) so their bubbles show: "Oops!" on the planet. The menu button hides in the magic show's clouds (`.sky`) and on the planet (`.planet`). The drawer is gone: the keepsakes are under **Items** in the menu (`#items`, `showItems`, `KEEPNAME`), the missing ones faint with the experience they come with.

**Version 116.** Birthday party with four friends, not five: my pet in the middle behind the table with one friend on each side, two in front seen from behind in the gaps; four gifts; no one at the end of the table.


**Version 117.** The roomba goes around the bed (`around()`: a corner of the bed first when the straight way crosses it). A tap on the books: he takes one from the shelf (`reading(true)`, `bookOut`), reads, and puts it back. The Christmas tree on the mantel stands on it. After typing he holds the laptop closed (`carry`) until it is back on the cabinet. A tapped thing gives a little shake (`nudge`, `jig`, `jiggled`): books, painting, lamp, broom, laptop, phone, radio and toys in the cabinet, TV. Thieves (sneak, torch, peek, duo, gnome) never hold umbrellas; the sneak's eyes stay in his head when he looks in. Light through the window lands away from the wall (from 5 to 39 below the horizon), so the floor by the wall and beside the cabinet is in the shade; shadows also stretch away from the lamp when it is on, and a little away from the window by day. Keepsakes are gone (`s.keeps` deleted on load): Items lists the things bought, and a new sheet, Experiences, lists the experiences bought (`s.exps`, filled for old saves from the keepsakes and `cooks`, `tricks`, `masks`). Book design options: docs/designs/books.png (code in books-options.js).

**Version 118.** The roomba goes around the bed for real: `around()` keeps the corner it heads for (`bot.via`) until it gets there (version 117 picked one each frame and stood still by its dock), the bed outline is round with room for the roomba, and behind the bed it is drawn before the bed (`botBehind`, with its dock). It goes onto the bed only when its job is on the cushion (`onBed`), climbing up and down with a tilt (`bot.lift`, `bot.tilt`, `drawBot`). The TV and the toys in the cabinet no longer shake when tapped (the radio still does). The bookshelf is option B (docs/designs/books-chosen.png): two cream ledges, pastel books with simple printed bands, a label, a small heart, star or moon, a ribbon, no gold lines; a stack with page lines; a candle; a star bookend.

**Version 119.** Shadows follow the lights (`LIGHTS`: the window by day, the lamp, the fire): `shade()` draws one shadow right under a thing and one cast away from each light, stronger with a stronger light; the bed has a shadow now; things against the wall (the fireplace, the cabinet) throw a soft shadow on the wall away from the lamp and the fire (`wallShadows`). The roomba plans its way with `route()`: points on a ring around the bed and the shortest chain that never crosses it, kept in `bot.path` until the job changes; version 118 went straight over the bed when dirt lay close to it. The sheep at the window: the third one, sleepy, tries a weak little jump, crashes into the fence and knocks it over, sleeps on it, and at 9.1 s the whole scene fades out.

**Version 120.** The singer at the window sings without the colored music notes floating up.
