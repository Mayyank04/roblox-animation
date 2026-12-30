# Style numbers

## Characters
| | scale | headk | faces | notes |
|---|---|---|---|---|
| Kid | .72-.74 | 1.28 | plain names (`happy`) | clean face |
| Adult | .97-1.0 | 1.10-1.12 | `a_` names (`a_dead`) | same drawing plus stubble and eye bags |
| Dad / grandad | 1.06-1.10 | 1.10 | plain | side hair, moustache, glasses |
| Tiny figure (in a snow globe) | .205 | 1.5 | plain | |

- Skin (250,206,18), roughness .3, coat .25. Clothes: roughness .34-.36, coat .15-.2. That shine is the style: matte characters look wrong.
- Give each character one bright shirt colour, one trouser colour, a print (`decal`) and one hat or hairstyle, so they are recognisable in half a second.
- Then/now pairs keep something in common (same shirt colours, same hat type) so the viewer sees it is the same person grown up.

## Camera
- Portrait lens, `fov` is vertical: 40-47 for one or two people, 32-38 for close props, 50-60 for a doorway or a group.
- Distance 9-15 units, camera height 3-5.7, looking slightly down. The subject's face sits between 30 % and 55 % of the height.
- Leave the top 20 % calm: the title covers y 190-380 of 1920.
- Always moving: `K` or `sm` push of .4-1.5 units per shot. `cam()` adds a small handheld drift by itself.
- `shake` = `1-2 * imp(t, hit_time, 6)` on impacts.

## Light (per set, area lights, energy in watts)
| Light | position from set centre | energy | colour |
|---|---|---|---|
| Key, size 3-3.5 | (-3.5,-10,8) | 330-620 | near white (255,250,244) |
| Fill, size 3 | (5,-8,6) | 110-230 | warm (255,206,170) |
| Window or practical | at the window, facing in | 130-230 | cool by day, orange at sunset |
| Accent strip | high at the back wall | 60-150 | pink, blue or warm |

World light: `apartment.exr` at .55, mostly for reflections. View transform "Khronos PBR Neutral": it keeps colours clean. Do not switch to AgX or Filmic, which grey the yellow.

## Colour and mood
| Side | grade | extras |
|---|---|---|
| Happy, today | `grade(x,1.08)` | glow only |
| Warm memory (90s) | `memory(x)` then `grade(x,1.10)` | cream walls, orange fill |
| Sad now | `grade(x,.10,.84,.05)` | nearly grey, slightly blue |
| Turn back to happy | `sweep(x,t,a,(.10,.84,.05),(1.08,1,0))` | colour floods in behind a bright ring, on a door slam |

## Title
`text([('90s kids',124,YELLOW),('entertaining themselves:',66,WHITE)])`: first line 100-124 px, second 66-98. Keep every line under 1020 px wide (it stops with an error if not). Change it exactly on the cut.

## Timing (seconds)
- First frame already shows the joke's subject moving. Never open on an empty room.
- Anticipation .08-.2, hit in 2-4 frames, overshoot and settle .3-.6.
- Face change on the hit frame or 1-3 frames after it, never blended.
- Repeated actions speed up: clicks at .30 .66 .98 1.24 1.44 1.60 1.74 1.86 1.96.
- Hold the final reaction at least .5 s.

## Quality settings
1080x1920, 3 samples with OpenImageDenoise, 5 bounces, no caustics. Looks clean because lights are large and soft. Raise to 6 samples (`SPP=6`) only if a glass or metal close-up is blotchy.
