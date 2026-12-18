---
name: eboro-post-design
description: Design Eboro feed posts, stories and offer graphics as images. Use for العنوان والصورة, a new post, story, banner or profile picture.
---

# Eboro post design

Read `.claude/skills/eboro-instagram/SKILL.md` first for the brand, facts, files and how to talk to the owner (simple Egyptian Arabic; all public text in Italian).

1. Add a new `<section id="postN">` (1080×1350) or story (1080×1920) to `instagram/src/designs.html`, reusing its classes (`.yellow`, `.card`, `.btn.dark`, `.code`, `.phone`).
2. One message per image: big Italian headline (Nunito 900, 100–150px), one supporting line, one visual, one call to action.
3. Render: `node instagram/tools/render.js posts instagram/src/designs.html <dir> postN`, look at it, fix overlaps/edges, convert to JPG (quality 90) in `instagram/posts/`.
4. Hide any real address in screenshots. Use only the new logo files.
5. Add it to `instagram/kit.html` with caption (`eboro-caption`) and day, republish the kit, send the image to the owner.
