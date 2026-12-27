# Born in Lore — Cross-Device Install & Quick Start

This skill package is **100% self-contained** (includes Three.js `0.147.0`, all 5 `@font-face` fonts, sample sky-only plates, 52 reference frames, `measured_notes/`, `STUDIO_QUALITY_RULES.md`, and the v3 studio template).

## 1. Install the Skill Folder
Unzip `born-in-lore-skill-final.zip` so the folder `born-in-lore/` lives inside your agent's skills directory:
- **Windows:** `%USERPROFILE%\.gemini\config\skills\born-in-lore`
- **macOS / Linux:** `~/.gemini/config/skills/born-in-lore`

## 2. Install Dependencies (Once Per Device)
Prerequisites: **Python 3.10+** and **FFmpeg** on `PATH` (`ffmpeg -version`).

### Windows (PowerShell)
```powershell
cd "$env:USERPROFILE\.gemini\config\skills\born-in-lore\template"
.\setup.ps1
```

### macOS / Linux (Bash)
```bash
cd ~/.gemini/config/skills/born-in-lore/template
chmod +x setup.sh && ./setup.sh
```

### Manual (Any OS)
```bash
pip install -r requirements.txt
playwright install chromium
# Install ffmpeg: winget install Gyan.FFmpeg | brew install ffmpeg | sudo apt install ffmpeg
```

## 3. Start a New Video Project
Copy `template/` contents (`vendor/`, `fonts/`, `bgs/`, `scene_template.html`, `render_template.py`, `build_audio_template.py`) into a new project folder, then:
1. Build or supply your voiceover (`vo.mp3` / `vo.wav` at natural `160–175 WPM`).
2. Adapt `build_audio_template.py` → `mix.wav` + `cues.json` (spaced hero SFX, `-14.2 LUFS`).
3. Customize `scene_template.html` (keeping calibrated cel-shading, world-space UVs, 5-finger articulated hands, background DOF blur, consistent eye color, decluttered focus, and motivated transitions).
4. Preview keyframes first: `python render_template.py --preview`
5. Render full 1080p @ 30fps video + contact sheet: `python render_template.py`

> **Note:** On macOS/Linux, if Playwright WebGL flags behave differently from Windows D3D11, switch `--use-angle=d3d11` in `render_template.py` to `--use-angle=swiftshader` (CPU fallback) or `--use-angle=metal` (macOS).
