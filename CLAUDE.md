# ekbacke.se

Jakob's honey site, plain HTML/CSS on GitHub Pages (legacy build from `main`, custom domain via `CNAME`). The `ekbacke` skill (`~/.claude/skills/ekbacke/SKILL.md`) has the full workflow; read it before changing anything.

- `https://ekbacke.se/honung/` must never move: printed jar labels have a QR code to it. `/` only redirects there.
- Talk to Jakob in Swedish. Site text is Swedish.
- Exempt from the global Azure DevOps PBI rule: commit and push straight to `main`.
- Small text/status edits are published directly; new sections, images and design changes get a preview and Jakob's OK first.
- Images: `python tools/bild.py <photo> <name>` → `assets/img/`. Preview server: launch.json `ekbacke` (127.0.0.1:8766).
