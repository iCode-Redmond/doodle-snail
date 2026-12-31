# Doodle Snail

A first coding game for ages 5 and 6, played in the browser. No install and no login.

Play: https://icode-redmond.github.io/doodle-snail/

Tap the arrow tiles, press Go, and the snail draws the picture. Children do not need to read or type. A button reads each level out loud, and the light bulb lights up the next tile to tap.

| Levels | Idea |
|---|---|
| 1 to 8 | Arrows: lines, stairs, letters, a square |
| 9 to 14 | Colors |
| 15 to 21 | Slides: diagonal lines, a house, a fish, a heart |
| 22 to 27 | Repeat |
| 28 to 32 | Jump without drawing |
| 33 to 37 | Mazes: find a way around the rocks |
| 38 to 42 | Berries: plan a short trip |
| 43 to 47 | Fix it: find the wrong tile |
| 48 to 52 | Mirror: draw the other half |
| 53 to 57 | Memory: the picture hides |
| 58 to 62 | Big thinkers: few tiles, big pictures |
| 63 to 67 | Magic tunnels: go in one, come out of its twin |
| 68 to 72 | Super slippery: slide on ice until something stops you |
| 73 to 77 | Treasure hunt: get the key, open the door |
| Star | Draw anything and save the picture |

All levels are open from the start. Add `?l=15` to the link to open a level by number.

Finished levels are remembered in that browser only. The page sends nothing and has no ads, accounts or gallery.

## Test

`uv run --no-project --with playwright python tests/play_all.py`

It plays every level with the real buttons, following only the light bulb, and checks that one tap alone does not win.
