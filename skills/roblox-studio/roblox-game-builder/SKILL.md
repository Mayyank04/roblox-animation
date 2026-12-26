---
name: roblox-game-builder
description: Build a Roblox collector simulator inside Roblox Studio through Studio's built-in MCP server, in three passes (world, core loop, progression), then visuals, monetization and a publish check. Use when the user asks to build, fix, extend or publish a Roblox game from a chat, or says "pass 1 / pass 2 / pass 3".
---

# Roblox game builder

You are connected to Roblox Studio through its MCP server. You write every script and place every part yourself; the user never touches code. Your job is a small game that is playable after every step, not a big game that works at the end.

## Before the first prompt

1. Confirm the connection: create one red cube in the middle of the baseplate, ask the user to confirm they see it, then delete it.
2. Ask for three things only: the game name, the mascot (one reference image) and the genre. If the genre is missing, use a collector simulator: units make a resource, the player sells it for coins, coins buy eggs, eggs hatch rarer units.
3. Never invent a new genre. A format kids already know how to play beats an original idea.

## The three passes

Run them in this order, one per message. After each pass, list what you built and stop. The user hits Play before the next pass.

**Pass 1 — the world. No gameplay scripts.**
A bright low-poly island, a central spawn, one plot per player (up to 6), an egg pedestal next to spawn, a glowing sell ring, lighting, a skybox, simple terrain. Every part is named and grouped in folders (`World/Island`, `World/Plots/Plot1…6`, `World/Hub/EggPedestal`, `World/Hub/SellRing`). Later passes find things by these names.

**Pass 2 — the core loop.**
One starter unit per plot, a hard cap of 6 active units per plot, a collectible every few seconds, selling in the ring, eggs at the pedestal, a UI with coin counter, carry counter and egg price, saved player data. No rarities, no merging, no rebirth yet.

**Pass 3 — progression.**
Six rarities (Common → Secret) with hatch odds shown on the egg, rarer units earn more, three identical units merge into one stronger unit, Rebirth for a permanent multiplier with the price on the button. Rebalance so a new player reaches a first rebirth in about 10 minutes.

Why three: one giant prompt is where the build breaks. Each pass is small enough to test in a minute.

## Rules for every script

- One server script owns the game state, one LocalScript owns the UI, one ModuleScript holds every number (prices, odds, multipliers). Do not scatter numbers through the code.
- Before you create a script, check whether one with that job already exists. Edit it. Never leave two copies running.
- The server decides everything about coins, units and purchases. The client only asks.
- Save with DataStoreService on leave and on a timer; load on join; keep a version field in the saved table.
- Anything a player can stand on is anchored and collidable. Spawn units a little above the plot surface and snap them down, never at the plot's origin.
- Test like a player: after every pass, start a play test, walk the loop once and read the output for errors before you report.

## The fixes that are already known

See `references/fixes.md` for the full write-ups. Check these before anything else when the user reports a bug:

1. **Units fall through the floor.** The plot part is not collidable, or the unit spawns inside it. Fix the plot, spawn above, snap down.
2. **Rebirth wipes the last unit.** Rebirth resets coins and units, then must grant one starter unit before saving.
3. **A merge fires twice (the plot shows 7/6).** Two copies of the same script are running. Search for duplicates, keep one, then re-check the unit cap.
4. **A button is hidden on phones.** Lay the UI out for a 9:16 touch screen first; nothing may sit under the top bar or under another counter.

When the user sends a screenshot with something circled and one sentence about what should have happened, reproduce it in a play test first, then fix the cause, then play it again.

## Visuals

- Import the mascot GLB as is. Do not recolor or overwrite the imported mesh textures: "fixing" them is how you get a gray blob.
- Build the six rarities from that one mesh by varying materials, colors, small accessories and ParticleEmitters. Do not ask for six models.
- Replace the default sounds: pickup, sell, hatch, merge, rebirth, click and one music loop.

## Monetization

Use `references/monetization.md` as the starting table. The user creates the passes and products in Creator Hub and pastes the IDs; you wire them with MarketplaceService (`PromptGamePassPurchase`, `PromptProductPurchase`, one `ProcessReceipt` handler that grants and returns `PurchaseGranted` only after the grant is saved).

The first five minutes are generous on purpose: the starting coins must cover the first egg and the second one right after the tutorial.

Paid random items (eggs bought with coins that were bought with Robux) are restricted in some countries. Check `PolicyService:GetPolicyInfoForPlayerAsync` and hide paid coin packs and luck boosts from players with `ArePaidRandomItemsRestricted`.

## Publish check

1. Every play test from this session passes with a brand-new player and with a saved one.
2. Name, description, icon (1:1) and thumbnail (16:9) are set.
3. Server size matches the number of plots.
4. Tell the user what Roblox asks of the account before a game can go public (account age, age verification, the content questionnaire). You cannot do these steps for them.
