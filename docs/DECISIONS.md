# Decisions, taste and open questions

## Still to decide (designs exist, nothing is in the app)

1. **A fluffy rug** (decided: Cloud, sold in the shop since version 70) in place of the flat ellipse: 1 Shaggy, 2 Cloud, 3 Woolly rings, 4 Paw print. Asked again on 16 Dec 2026: not yet, keep the flat one. Prototype: `docs/designs/prototypes/rugs.html?rug=a` to `d`.

## Planned for later, not now

- **Gadgets to buy**, first a mini roomba. The owner wants a reason to want them: that is why poop and dust gather while he is away. The roomba is meant to clean up all dust bunnies; poop could stay the owner's job. The shop is there since version 69 and has its first 11 things since 70 (list in SPEC). The pet, and his friends, use a thing only once it is bought. Later the owner of a pet buys coins through the App Store; while the app is in development a tap gets a thing for free. More things will follow. Version 71, after his comments: the first big bed was "super flat" with a shadow that made it float, the big-pixel rug "too pixelated and confusing", the first books "ugly"; toys, weights and radio belong in a cabinet, not on the floor. Version 74: the first experience to buy, a chef dinner of 40 seconds. Version 86: a magic show, a spa day and a dance party. They should "have a satisfying and not rushed length" (87), and the aliens and raccoons from outside the window come to the party.

## Chosen

- **The look (version 50):** soft light everywhere; finer pixels with more texture only on the fireplace, the things on the mantel, the toys and the holiday decorations. The animals, the dust bunnies, the Christmas tree with its presents and the rest of the room keep the big pixels. Prototypes: `docs/designs/prototypes/soft-texture.html`, and `dense.html?k=2` to `4` for the whole room in finer pixels.
- **The pets (version 58):** the same big pixels as always with more colors (look 1 of `docs/designs/prototypes/pets.html?pets=1` to `4`). Look 2, finer pixels with big shiny eyes, was in the app for a short while (56, 57): "too baby like", also with smaller eyes. So: no big shiny eyes, and nothing that looks "emboss cold and ugly".
- **Christmas since version 73: no big tree any more.** Garland on the fireplace, colored string lights if bought, a little tree on the mantel in place of the plant, a couple of presents at the bottom left of the fireplace.
- Before that: **Christmas tree (version 55): Puffy.** Three soft round tiers with a dark outline like the animals, red pot, small star, 9 colored balls, three presents, no beads, no snow. Chosen from six (`docs/designs/prototypes/trees-simple.html?tree=3`). Taken back before: small pixels (50), balls and beads in big pixels (51), jagged with tiny lights (52).
- Designs are shown on a Claude design canvas, where he can zoom, move and delete, not on a web page.
- A web app on GitHub Pages instead of the first version, an iPhone widget that could not move fast enough (its code is in `docs/widget/`).
- Until version 72: Christmas tree: option B, right corner, big; the window moves to the middle and the floor lamp goes away while it stands. The fireplace must stay.
- House colors: all palettes in Settings except Forest. **Blush is the standard.** At night (version 62) the others lean toward purple like Blush ("Night 2"): near-black walls looked "awful, too dark", and firelight makes blue and green walls muddy. Shown, not chosen: Night 1, and new sets peach, berry, evening sky, sage (`docs/designs/prototypes/house-nights.json`). No hardwood floors.
- Six animals, all walking on two feet like the bear, each with its own toy.
- Christmas at the fireplace: a simple garland on the mantel only, two red stockings. No blue one, no garland around it, no bow.
- The Friend button took the place of Play and is the last one on the right. Its ring is Fun: play with the owner and time with a friend both fill it. (It was split into Fun and Friends for a while, and joined again on request.)
- Study means school: he leaves with a backpack until Smarts are full or Home is tapped. Fire and candle go out meanwhile.
- Upright only.

## Taste, learned the hard way

- **Rain and thunder are one weather,** not two (version 54). Thunder comes 20, 50, 10, 40, 20 seconds apart, over and over, his own numbers (version 67): every 35 to 90 s was so rare that he thought it was gone, and rain at .8 covered it.
- **Sound:** every sound was first too loud or too high. Rain, wind, thunder and fire are whispers; thunder has ten kinds so it is never the same crack; beeps are low and round; a tune plays once, not in a loop. No single high tones (a "drip" was heard as a whistle).
- **Breeze and birds, first try rejected:** slow curling lines looked "weird" (it should be quick and soft, with leaves that fade), and low, plain sliding tones for birds "sound awful".
- **Pace of movement:** calm. Activities last long enough to watch. Walking is slow unless he is excited.
- Magic show (90): music under the tricks too ("too quiet"), fireworks and a faster flight in the sky, no bird at the end: the magician waves and vanishes.
- Music of the ride in the sky: 5, "Over the moon, grand" (89), asked for as "grand orchestral, with passion and dreamy vibes, melancholy but happiness", like a Disney song.
- Party music: "Skyline" (6), uplifting trance, chosen from eight in `docs/designs/prototypes/party-music.html` (88). Replaced in 107: synthesized songs "sound fake, MIDI, not real productions"; he made "Wistful Release" with Suno, chose the 1:34 cut over stretching the party to 4:09.
- Radio music: upbeat, happy, modern and cool (version 77). Slow little tunes "sound made for babies".
- A friend's visit fills Fun a mark a minute (version 76); a mark in 4 minutes was "too slow".
- **Pace of needs:** the owner wants things to do, often. Fun falls fast and rises slowly, Smarts fall fast, Health falls from hunger, dirt and tiredness. But he did not like it when Energy ran out quickly.
- **Arms are tiny stubs.** Long arms were rejected three times. Dancing is swaying with the feet on the floor, not jumping.
- **Exercise must read at a glance:** dumbbells, nothing else. Earlier squats and push-ups "looked weird".
- **Faces tell the truth:** happy eyes and hearts over the head when happy (no heart eyes), tears and broken hearts when not. A friend who visits looks sad when he is unwell.
- Being bored does not stop him from playing with a friend; hunger, sleepiness, sickness and dirt do.
- He cleans one dust bunny, only when he is smart and there are at least 4, and not every time. The rest is for the owner.
- Not smart, he sometimes burns his paw a little at the fire.
- Presents: detailed (lid, bow, pattern) but small, about 7 by 8 pixels at most; 10 by 10 was "too big" (64, 65); so were 9.6 by 10.6 in version 79, now about 7 by 8 and 6 by 7 (84).
- He grows up (version 68): puppy as before, young from day 7, mature from day 21. Looks shown on the canvas first.
- A friend does not play in a filthy home (poop, dust bunnies and spilled food): disgusted, in the bottom left corner; my pet is sad and Fun goes down.
- Daylight in the room (version 65): a little dimmer and warmer than before ("too bright", "a little more cozy"). The pet and the window stay clear: a strong tint over everything looked muddy.
- View outside the window: the garden. The mountain lake was tried in versions 61 and 62 and taken back. The garden (version 60, again since 63): the same garden in finer pixels, the tree on the right; at night a few fireflies low down and stars that flicker at random, "nice and dreamy", not overdone. Flower garden, village and mountain lake were shown and not chosen.
- The room gets dim and orange with the sunset (version 72): it used to stay "as bright as day" until 15 minutes after it. No shadow under either bed.
- Holiday decoration: some, "nothing crazy".
- Window events (91): the first 10 s after he goes to school or to sleep, then one every 20 s ("we will have to create many more"); from 94 every 30 s after the first.
- Window events (92): 20 new ones from my list of ideas, all chosen by the owner.
- Window events (93): rain scenes with umbrellas, more ghosts, and nothing important behind the window bars (the owner's rule, for old and new scenes).
- Small sounds (95): the xylophone-like blips "sound like they are made for babies, very ugly". Four options; he chose D, Bloop ("beautiful").
- Cooking for a friend (95): after the chef dinner is bought, my pet sometimes cooks for a visiting friend, who alone eats.
- Version 96: always a little spilled food, more and wider when less smart; "he should get hungry a little faster": 45 to 39 minutes a mark (36 made a working day alone end sick). Movie night as he described it, step by step.
- Radio (97): the three old songs went ("I don't like the current one"); he wanted catchy, melancholy but happy, orchestral and deep house, not for kids. Four options (docs/designs/radio.html); he chose A, Late train.
- Version 100: the laptop types with option V3 of the typing sounds (from his own typing video, softer, slower, less bass); a banana on the lid, not a heart.
- Version 101: "It should all be connected as one piece so whatever happens above will also happen there. Menu should float on top." The room runs under the buttons.
- Paintings (102): famous paintings with our pets; "simple enough to be clear what they are"; Mona Lisa gets her long dark hair; American gothic instead of the pearl earring; each sold on its own in the shop.
- Banana logo (103): "looks like a smile"; four options, he chose A, the tilted banana, "higher resolution": drawn smooth, not in pixels.
- Headphones (106): first smaller on the cabinet (102), then "remove the headphones completely from the shop".
- Banana logo (107): "should look like the Apple logo but a banana": flat, one color (not yellow), minimal, centered, bigger. Laptop to the left of the cabinet top; the upright phone gets a visible charging stand; the laptop is used as long as the TV (2 minutes).
- Version 108: "feed should go down faster, same as wash and heal" (only while the app is open, so a working day alone stays safe); friends fill Fun slower so they stay longer; tricks and face masks with friends, short like the cooking (about 15 to 20 s); swipe down closes the sheets; no "metal high pitch" in the typing.
- Version 110: "the tv sounds are significantly more loud than the laptop sounds - make sure all the sounds have pretty much the same loudness"; window events lower "since they are outside, a little higher if the window is open". The laptop is carried on its side.
- Version 112: the birthday party as he described it; music made here, soft, background (the radio's song); on the other planet the room is gone like in the sky of the magic show; same price as the others. The drawer: option D, at the bottom between the TV and the menu, empty cubbies shown; older pets get the five keepsakes. The details of the other keepsakes' snippets are to be discussed.
- Version 114: birthday fixes he asked for: "make them all arrive at the same time", friends "should sit on both sides" of the table, the cake was "too quiet", the light "should come out of the cake and go up in the middle" with "a woosh sound, build up into the other planet", and the planet should be busy: "buildings in the background, aliens driving, walking, pushing a stroller, sipping coffee".
- Version 115: friends "sit facing each other", with gaps so the far faces show; the birthday song only "the initial 6 famous notes"; the long woosh starts with the song; the alien must say "Oops!"; menu button and drawer hidden on the planet and in the magic clouds; then "I changed my mind on the drawer": keepsakes go in a new submenu, Items.
- Version 116: four friends instead of five, so no one sits alone at the end of the table.
- Version 117: roomba "should go around the bed"; tap feedback "a little subtle shake", none for dust bunnies and poop; "thieves should not have umbrellas ever"; shadows checked: the window light no longer reaches the floor by the wall; keepsakes dropped ("we won't collect those anymore"): Items shows things bought, new Experiences shows experiences bought. Books look "too formal and ugly": options A–D in docs/designs/books.png, waiting for his choice.
- Version 118: books option B "with the candle and more detailed look no emboss"; roomba around the bed, onto it only "if there's something to clean on bed", tilting on the edges; no shake for TV and toys. Shadows checked again by day, at sunset, at night with lamp and fire.
- Version 119: shadows wrong "around the bed, the tv, the gifts, the food bowl. And check the walls too" -> shadows now cast from the window, lamp and fire, and on the walls; roomba "doesn't go around the room" (it crossed the bed when dirt was near it) -> route around the bed; sheep: the last one crashes the fence, lies there, then it all disappears.
- Version 120: "remove from out of window events that floating music note" (the singer's notes).

- **Version 121:** the fireflies disco at night (the disco ball on its string, with colored lights) is gone from the window. The singer's notes are back (taken out by mistake in 120).

- **Version 122:** new night window scene, fireflies: a cloud of them drifts through the yard (far ones small and dim, near ones big and bright), and the nearest one comes up to the window, looks in and winks. Picture: `docs/designs/fireflies.png`.

- **Version 123:** new home "Cozy", made from the owner's own pictures (source in `art/Home 1`, not in git). Each piece is a small picture inside `index.html` (4 pixels to an art pixel, darker copy fades in by night); fire, flames, glows, sky, clock hands, TV light, string lights, dock and the pet stay drawn. The TV faces the bed and shows its picture only as light on its side. Every save is moved to this home once (`s.cz`). Letters are always light in this home.

- **Version 124:** Cozy home: the drawn roomba, floor lamp, logs and fire are back (pictures removed); light letters only on the top band and the buttons, so the menu reads again; he watches TV in front of its screen and the light goes up and right toward the bed; the floor stretches to the bottom of the screen.

- **Version 127:** while my pet is busy with something long (laptop and the like), a visiting friend keeps busy: sits by the fire, naps in the bed, watches TV (switching it on and off himself) or walks around, and joins again when my pet is free.

- **Version 130:** the backyard, a second place from the menu ("Backyard" / "Home", the owner's choice). Made from the owner's own pieces. Outside he walks around what stands there, smaller at the back, his back turned when he walks away; Sleep is the hammock, Wash the hot tub, idle visits the hammock, tub and table; friends there only talk, toss, tag and hang out; weather, wind, day and night as inside. TV, radio and window passers stay inside. Still to come: the sideways sitting pose for the table, snow on the umbrella and tub rim, holidays outside.
