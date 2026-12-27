# PetersGang Studio Skill (by YTLabs)

Drop-in AI agent skill for producing high-retention `9:16` Roblox story Shorts (`1440x2560 @ 60 fps`, BT.709, faststart, true stereo `-9.5 LUFS`).

**Credits:** **YTLabs** — see `CREDITS.md`.

## Package Contents
- `SKILL.md` — Core zero-error production spec (including Studio v5 proven fixes: forward `FacePlate`, throne/chair axis check, hair/crown & grounding audits, low-TDP `0.5x` slow-mo 60 fps capture, and zero-delay `ColorCorrectionEffect` lighting).
- `CREDITS.md` — Attribution to **YTLabs**.
- `references/petersgang_500_point_teardown.md` — Full 500-point forensic style teardown.
- `references/my-notes/` — All 7 companion rule bibles (`1,800` rules total) plus `LORE.md` and `what-works.md`:
  - `ROBLOX_CATALOG_DESIGN_BIBLE.md` (`200` rules)
  - `ROBLOX_ENVIRONMENT_REALISM_100.md` (`100` rules)
  - `ROBLOX_FINAL_TWEAKS_VERIFICATION_100.md` (`100` rules)
  - `ROBLOX_TWO_WORLD_BLUEPRINTS_200.md` (`200` rules)
  - `ROBLOX_CAST_30_AVATARS_300_NOTES.md` (`300` rules)
  - `ROBLOX_ANIMATION_DIRECTION_500.md` (`500` rules)
  - `ROBLOX_400_CRITICAL_FIXES.md` (`400` rules)

## Install
Extract the `petersgang-studio/` folder into your skills directory:
- Antigravity / Gemini config: `%USERPROFILE%\.gemini\config\skills\petersgang-studio\`
- Reload or start a new session and reference `petersgang-studio`.

> Note: Companion CLI scripts referenced in Section 3 (`make_video.py`, `post.py`, `ui_cards.py`, `frame_qc.py`, `script_check.py`) live in the `town-story-engine-main` project workspace and are not bundled inside this skill zip.
