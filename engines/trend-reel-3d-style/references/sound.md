# Sound

`S('name',time,gain_dB,length,start_offset,pitch)`. Leading silence is removed, so `time` is when it is heard. Files are in `<studio>/sfx`; put reel-specific ones in the reel's own `sfx/`.

| Use | Sounds |
|---|---|
| Squish, stretch | squelch, stretch1, stretch2, jelly, wobble2, Bouncy Cartoon Pop, Soft Bubble Pop, Digital Liquid Bloop |
| Pops, blinks | Single Bubble Pop, Rapid Bubble Pops, Water Drop Pop, Hollow Water Pop, Water Droplet Plop, Quick Cork Pop |
| Boing, bonk | boing, twang, Cartoon Spring Boing, Cartoon Squeak, Punchy Slap Smack |
| Hits | Heavy Impact Slam, Heavy Punch Impact, Cinematic Bass Boom, Cinematic Sub Boom, fall, fall2 |
| Goo | splat1, splat2 |
| Break, tear | woodsnap, woodsnap2, crunch, chip, tear, tear2, Paper Rip, Paper Crumple, Glass Shatter Debris, Quick Whip Snap |
| Pencil, pen, desk | pen1, pencap, scrib, write, Snappy Wood Tap, Crisp Mouse Click, Fast Ratchet Clicks |
| Eating | bite1, bite2, bite3, munch |
| Whoosh | Soft Air Swish, Soft Air Whoosh, Fast Air Whoosh, Deep Air Whoosh, Heavy Wind Whoosh, Fast Transition Whoosh, Fast Transition Swoosh |
| People | kids, kids2, yay, wow, laugh, gasp, snore, snore2 |
| Doors, feet | barn, creak, creak2, latch, shut, bell, boots, suitcase, locker |
| Sparkle, joy | choir, Fairy Dust Sparkle, Magic Sparkle Chime, Magical Sparkle Chime, Ascending Magic Sparkle, Two-Tone Magic Ding, Success Chime Ding, Bright Bell Ding, Crisp Bell Ding, sleigh, sleigh2 |
| Fail, awkward | scratch, trombone, Wrong Answer Buzzer, Awkward Silence Crickets, Dramatic Reveal Sting, clock, wind |
| Build-up | riser, Sci-Fi Rising Whoosh |
| Other | cam, Camera Shutter Click, Crisp Finger Snap, Blade Unsheathe, Sword Metallic Ring, Steam Release Hiss, Soft UI Notification |

More sounds: the vidIQ sound-effect search was free when these reels were made, if that connector is there. Check before anything that costs credits.

## Music
`music('track',from,to,start_in_track,level,filter)`. Two moods per reel, switched on the picture. Presets: `BRIGHT`, `SMOOTH` (slow, warm), `SAD` (turns a happy tune into its slow, muffled ghost; pass `speed=.78`).

| Track in `music/` | Used for |
|---|---|
| Happy Happy Game Show | today, bright, funny |
| Smooth Lovin (sax part from 82.36 s) | slow, over-romantic: 90s kids. About 76 BPM, half of Game Show's 152, so the switch keeps the pulse |
| Jingle Bells, Deck the Halls B, Silent Night | Christmas. Short excerpts only (the originals from 60 s, 10 s and 24 s) |

All by Kevin MacLeod (incompetech.com), licensed CC BY 4.0: free to use, also in monetised posts, **with credit**. Give the user the line to paste, naming only the tracks used:

> Music: "Track name" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0

Other moods: more of that library is on incompetech.com if the network allows it, or use the user's own music folder.

## Mix
`finish()` dips music by up to 36 % under effects and writes `work/mix.wav` (-14 LUFS) and `work/mix_sfx.wav` (effects only, -17 LUFS). Peaks stay under about -1 dB. `chain.sh` makes one MP4 from each.
