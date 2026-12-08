---
name: eboro-reel
description: Build animated Eboro Reels/videos (motion, kinetic typography, 3D) as MP4. Use for المونتاج, Shorts/Reels, or any video request.
---

# Eboro reel

Read `.claude/skills/eboro-instagram/SKILL.md` first for the brand, facts, files and how to talk to the owner (simple Egyptian Arabic; all public text in Italian).

1. Start from a script (`eboro-script`) or one of the templates: `instagram/src/reel.html` (motion, 15 s), `reel_type.html` (kinetic text, 20 s), `reel_3d.html` (3D fly-through, 30 s).
2. A reel page is 1080×1920 and exposes `window.setTime(t)`; all motion must be a pure function of t (no CSS animations or timers), so frames render deterministically.
3. Preview 6–8 key frames as a contact sheet before the full render; fix text touching edges and overlaps.
4. Render frames: `node instagram/tools/render.js reel <page> <framesDir> <seconds>`, then ffmpeg (command at the top of render.js) to `instagram/posts/<name>.mp4`.
5. Export silent; tell the owner to add trending music inside Instagram. Send the MP4 and an Italian caption.
