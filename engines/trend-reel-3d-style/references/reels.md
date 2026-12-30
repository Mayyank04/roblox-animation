# The two approved reels

## Christmas as a kid vs now (37.5 s, 17 shots) - `examples/christmas`
Title: "Christmas / as a kid" (white), "Christmas / now" (red) from 14.0, "Some things / never change" (white) from 34.9.

| Time | Set | Kid side | Time | Set | Now side |
|---|---|---|---|---|---|
| 0-2 | hall | kid bursts through the door, cousins behind | 14-17 | hall | same door opens slowly, alone, grey |
| 2-4 | living | kids run and dive at the presents | 17-19 | living | tiny present, crickets, then a doorbell "!" |
| 4-6 | kitchen | hands grab cookies, cheeks full | 19-22.5 | entry | cousins at the door, colour floods back, group hug |
| 6-8 | living | opens socks: disgust | 22.5-25 | kitchen | cookies burnt |
| 8-10 | living | biggest present crashes down | 25-27.5 | living | opens socks: holy light, happy tears |
| 10-12 | arch | dad with the camcorder | 27.5-29.5 | chair | all three asleep |
| 12-14 | chair | dad asleep, kids wrap him in lights | 29.5-34.5 | entry, arch | everyone leaves, old dad alone |
| | | | 34.5-37.5 | arch | they run back: one last hug |

Why it works: every "now" shot repeats a "kid" shot in the same set with the opposite feeling, and the ending turns it warm.

## Today's kids vs 90s kids (30.23 s, 14 shots) - `examples/kids-vs-90s`
Title: "Today's kids / entertaining themselves:" (white), "90s kids / entertaining themselves:" (yellow) from 4.59, "90s kids / with today's toys:" from 26.82.

| Frames | Set | Gag | Useful code |
|---|---|---|---|
| 0-50 | now | stretches a squishy stick, it snaps back | `Stretch` class in sets.py |
| 50-99 | kit | squeezes dumplings | squash on three beats |
| 99-138 | now | squeezes an alien, eyes pop out | `aeye`, `astk` props |
| 138-197 | ret | closes one eye, then the other | `a_winkL/R`, face list `WK` |
| 197-288 | ret | what he sees: the snow globe hops left and right, faster and faster | camera swaps in `HOP` |
| 288-400 | cls | stabs an eraser until it splits | `stabw`, `erasers`, `holes`, `burst` |
| 400-462 | ret | clicks a pen faster and faster | click times |
| 462-531 | ret | takes the pen apart, spring launches and bonks him | continuous flight path |
| 531-616 | cls | rubber-pencil trick, hypnotised | bendable `Rod`, `hypno` |
| 616-692 | ret | too much pencil lead, it snaps | |
| 692-805 | st | chews a pencil like corn, shows it off proudly | dented `Rod`, sparkles, choir |
| 805-907 | now | **added:** gets the alien toy, stabs it, purple goo everywhere | `goo`, `gooh`, `GH`, `GT` |

Changed from the reference: a pencil pressed into the arm became the pen spring gag; brand shirts became RAD / HOOPS 90; the ending is new.
