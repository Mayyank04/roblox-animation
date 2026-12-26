# Known fixes

## 1. Units fall through the floor
Symptom: a hatched unit appears and drops out of the world.
Cause: the plot surface has CanCollide off, or the unit is spawned at the plot's centre point, inside the part.
Fix: make the plot surface anchored and collidable; spawn the unit 3 studs above a free slot; anchor the unit root after it is placed.
User sentence that triggers it: "Hatched units should stand on my plot, not fall through it."

## 2. Rebirth wipes everything
Symptom: after Rebirth the plot is empty and the player cannot earn the first coin again.
Cause: the reset runs, but nothing grants the starter unit.
Fix: rebirth = reset coins and units, raise the multiplier, grant one starter unit, save. In that order.
User sentence: "After a rebirth, I should still have one starter unit."

## 3. Every merge fires twice (7 units out of 6)
Symptom: counters jump by two, the plot shows more units than the cap.
Cause: two copies of the same server script. It is not the merge logic.
Fix: list every script in ServerScriptService and StarterPlayer, delete the duplicate, re-run the cap check on every plot.
User sentence: "Every merge runs twice and my plot shows 7/6. Check whether there are two copies of the same script and keep only one."

## 4. The egg button is hidden on phones
Symptom: on a phone the buy button sits under the coin counter.
Fix: anchor HUD elements to screen edges with scale, not offset; test in the device emulator at 9:16 before reporting.
