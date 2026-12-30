# Roblox Animation — Engines, Kits & AI Skills

A curated, organized collection of engines, production kits, and AI agent skills for creating Roblox-style blocky 3D story shorts, vertical animations (YouTube Shorts / TikTok / Reels), and Roblox Studio scenes using **Blender**, **Roblox Studio (MCP)**, **Three.js / Remotion**, and **Claude Code / AI coding agents**.

## Repository Structure

```text
roblox-animation/
├── engines/
│   ├── animated-shorts-kit/        # Three.js + Remotion viral story shorts kit
│   ├── aura-reel/                  # Code-only Three.js vertical "aura" VFX reel engine & skill
│   ├── blocky-3d-story-video/              # Three.js + Remotion blocky 3D story engine & SFX
│   ├── blocky-3d-story-video-antigravity/  # Blocky 3D Story Video — Antigravity Edition (9:16 Full HD)
│   ├── free-shorts-skill/          # Town Story Engine (free-shorts-skill edition + Sketchfab props)
│   ├── gigabyte-kit/               # GigaByte Blender Python toolkit
│   ├── nocodehack-roblox-engine/   # NoCodeHack Roblox Engine (1,100+ GLB assets + skill)
│   ├── roblox-in-this-town-shorts/ # TypeScript/React blocky 3D "In This Town" shorts engine & SFX
│   ├── soovwrld-ultimate-animation-kit/ # Cinematic Blender blocky 3D kit (rigged cast, harbor set, FFT ocean)
│   ├── town-story-engine/          # "In this town..." full production engine & Claude skills
│   ├── trend-reel-3d-style/        # Trending meme reel remake engine (glossy yellow-noob Roblox 3D + RIFE)
│   └── video-replicate/            # Frame-by-frame video editing replication skill & kits
└── skills/
    ├── blender/
    │   ├── blocky-shorts-in-this-town/  # "In This Town" blocky 3D shorts skill & SFX
    │   ├── blocky-shorts-nick-smith/    # Blocky Shorts (code or Blender)
    │   ├── gigabyte-blender/            # GigaByte Blender MCP story shorts skill
    │   ├── petersgang-studio/           # PetersGang Studio 9:16 60fps skill (YTLabs)
    │   ├── roblox-shorts-ia/            # Spanish Blender blocky shorts skill (Nuko)
    │   └── snx-style-skills/            # Snx Style (style, camera movement, 3D bug check)
    ├── roblox-studio/
    │   ├── roblox-game-builder/         # Collector simulator builder via Studio MCP
    │   ├── roblox-in-this-town/         # "In This Town" stories inside Roblox Studio MCP
    │   ├── roblox-story-shorts/         # End-to-end Roblox Studio + Lua + local TTS shorts
    │   └── roblox-tiktok/               # 25–30s vertical game promo Shorts/TikTok skill
    └── video-styles/
        └── born-in-lore/                # 2D graphic-novel & chibi storytelling video kit (1080p)
```

---

## Engines & Production Kits

| Project | Stack | Description | Docs |
| --- | --- | --- | --- |
| [**blocky-3d-story-video**](engines/blocky-3d-story-video) | Three.js, Remotion, Python | Blocky 3D story video engine with TTS alignment, storyboard sheets, QA scoring, and bundled sound effects. | [SKILL.md](engines/blocky-3d-story-video/SKILL.md) · [README.txt](engines/blocky-3d-story-video/README.txt) |
| [**blocky-3d-story-video-antigravity**](engines/blocky-3d-story-video-antigravity) | Three.js, Remotion, Python | Antigravity Edition (9:16 Full HD 1080×1920) of the Blocky 3D Story Video engine with bundled SFX and references. | [SKILL.md](engines/blocky-3d-story-video-antigravity/SKILL.md) · [README.txt](engines/blocky-3d-story-video-antigravity/README.txt) |
| [**animated-shorts-kit**](engines/animated-shorts-kit) | Three.js, Remotion, TypeScript | Viral-style animated story shorts kit supporting both flat-2D-in-3D toon and blocky 3D styles. | [SKILL.md](engines/animated-shorts-kit/SKILL.md) |
| [**aura-reel**](engines/aura-reel) | Three.js, Node.js | Code-only vertical "aura" VFX reel engine (9:16, 10–80s) with blocky characters, camera/FX modules, captions, and `SKILL.md`. | [SKILL.md](engines/aura-reel/SKILL.md) |
| [**nocodehack-roblox-engine**](engines/nocodehack-roblox-engine) | Python, GLB/3D Assets | Full Roblox-style 9:16 animation engine with 1,100+ bundled GLB props/characters, audio, and agent skill. | [README.md](engines/nocodehack-roblox-engine/README.md) · [SKILL.md](engines/nocodehack-roblox-engine/skills/roblox-engine/SKILL.md) |
| [**roblox-in-this-town-shorts**](engines/roblox-in-this-town-shorts) | TypeScript, React, Node.js | Code-driven vertical blocky 3D story shorts engine with places/faces library, 54 OGG SFX, and `.agents` skill. | [AGENTS.md](engines/roblox-in-this-town-shorts/AGENTS.md) · [SKILL.md](engines/roblox-in-this-town-shorts/.agents/skills/roblox-in-this-town-shorts/SKILL.md) |
| [**soovwrld-ultimate-animation-kit**](engines/soovwrld-ultimate-animation-kit) | Python, Blender | Cinematic blocky toy-style 3D shorts kit in Blender with rigged characters, night-harbor `set.blend`, FFT ocean water, volumetric fire, and captions. | [README.md](engines/soovwrld-ultimate-animation-kit/README.md) · [SKILL.md](engines/soovwrld-ultimate-animation-kit/SKILL.md) |
| [**town-story-engine**](engines/town-story-engine) | Python, Blender, Claude Skills | End-to-end "In this town..." production engine with character builder, staging, voiceover, and QA skills. | [README.md](engines/town-story-engine/README.md) · [CLAUDE.md](engines/town-story-engine/CLAUDE.md) |
| [**free-shorts-skill**](engines/free-shorts-skill) | Python, Blender, Claude Skills | Town Story Engine (`free-shorts-skill` edition) with expanded Python scripts, generated facial expressions, and Sketchfab GLB props. | [README.md](engines/free-shorts-skill/README.md) · [CLAUDE.md](engines/free-shorts-skill/CLAUDE.md) · [CHANGELOG.md](engines/free-shorts-skill/CHANGELOG.md) |
| [**trend-reel-3d-style**](engines/trend-reel-3d-style) | Python, Blender, RIFE | Remakes trending meme reels (TikTok / Reels / Shorts) as glossy yellow-noob Roblox 3D animations with 104 MP3 SFX and RIFE interpolation. | [SKILL.md](engines/trend-reel-3d-style/SKILL.md) |
| [**gigabyte-kit**](engines/gigabyte-kit) | Python (Blender) | Modular Blender Python kit (`cast`, `director`, `faces`, `look`, `mats`, `post`, `render`, `story`, `town`). | [gigabyte-kit/](engines/gigabyte-kit) |
| [**video-replicate**](engines/video-replicate) | JavaScript, FFmpeg, Assets | Skill and asset library for replicating the editing of a reference video shot-by-shot and frame-by-frame. | [README.md](engines/video-replicate/README.md) · [SKILL.md](engines/video-replicate/SKILL.md) |

---

## AI Agent Skills

### Blender Workflows

| Skill | Description | Entry Point |
| --- | --- | --- |
| [**blocky-shorts-nick-smith**](skills/blender/blocky-shorts-nick-smith) | Turns one idea into a finished vertical 3D blocky story Short in code or Blender. | [README.md](skills/blender/blocky-shorts-nick-smith/README.md) · [SKILL.md](skills/blender/blocky-shorts-nick-smith/SKILL.md) |
| [**blocky-shorts-in-this-town**](skills/blender/blocky-shorts-in-this-town) | Vertical 9:16 3D comedy storytime shorts ("In this town...") with bundled JS/Python scripts and WAV SFX. | [SKILL.md](skills/blender/blocky-shorts-in-this-town/SKILL.md) |
| [**gigabyte-blender**](skills/blender/gigabyte-blender) | Builds viral vertical "In this town..." Roblox-style shorts directly inside Blender via MCP. | [SKILL.md](skills/blender/gigabyte-blender/SKILL.md) |
| [**petersgang-studio**](skills/blender/petersgang-studio) | High-retention 9:16 Roblox story Shorts (`1440×2560 @ 60fps`) production skill for `town-story-engine` (by YTLabs). | [README.md](skills/blender/petersgang-studio/README.md) · [SKILL.md](skills/blender/petersgang-studio/SKILL.md) |
| [**snx-style-skills**](skills/blender/snx-style-skills) | Three modular Blender skills: R6 blocky style, camera movement choreography, and pre-render 3D bug checks. | [README.md](skills/blender/snx-style-skills/README.md) |
| [**roblox-shorts-ia**](skills/blender/roblox-shorts-ia) | Spanish-language Blender blocky 3D story shorts workflow with voiceover and subtitles (Nuko). | [LEEME.md](skills/blender/roblox-shorts-ia/LEEME.md) · [SKILL.md](skills/blender/roblox-shorts-ia/SKILL.md) |

### Roblox Studio Workflows

| Skill | Description | Entry Point |
| --- | --- | --- |
| [**roblox-in-this-town**](skills/roblox-studio/roblox-in-this-town) | Narrated 9:16 "In this town..." Roblox story shorts built directly inside Roblox Studio over MCP. | [README.md](skills/roblox-studio/roblox-in-this-town/README.md) · [SKILL.md](skills/roblox-studio/roblox-in-this-town/SKILL.md) |
| [**roblox-story-shorts**](skills/roblox-studio/roblox-story-shorts) | End-to-end Roblox Studio + Lua + local AI voiceover workflow for ~50s vertical story shorts. | [README.md](skills/roblox-studio/roblox-story-shorts/README.md) · [SKILL.md](skills/roblox-studio/roblox-story-shorts/SKILL.md) |
| [**roblox-game-builder**](skills/roblox-studio/roblox-game-builder) | Builds a Roblox collector simulator inside Roblox Studio via MCP in structured passes. | [SKILL.md](skills/roblox-studio/roblox-game-builder/SKILL.md) |
| [**roblox-tiktok**](skills/roblox-studio/roblox-tiktok) | Turns one line into a 25–30s vertical story promo video (TikTok / Shorts / Reels) for a Roblox game. | [SKILL.md](skills/roblox-studio/roblox-tiktok/SKILL.md) |

### 2D & Narrative Video Styles

| Skill | Description | Entry Point |
| --- | --- | --- |
| [**born-in-lore**](skills/video-styles/born-in-lore) | 2D graphic-novel and chibi storytelling video kit (`1920×1080 @ 30fps`) with 52 reference frames, fonts, and style guide. | [SKILL.md](skills/video-styles/born-in-lore/SKILL.md) · [README.txt](skills/video-styles/born-in-lore/README.txt) |

---

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Mayyank04/roblox-animation.git
   cd roblox-animation
   ```
2. **Pick a workflow:**
   - For **Blender**, open any folder under `skills/blender/` or `engines/town-story-engine/` and follow its `README.md` / `SKILL.md`.
   - For **Roblox Studio (MCP)**, check `skills/roblox-studio/`.
   - For **Three.js / Remotion**, check `engines/blocky-3d-story-video/` or `engines/animated-shorts-kit/`.
3. **Install a skill in your AI coding agent** (Claude Code, Cursor, Antigravity, etc.) by copying or symlinking the desired skill folder containing `SKILL.md` into your agent's skills directory.
