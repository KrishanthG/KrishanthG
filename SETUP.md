# Setup — Krishanth G GitHub Profile Dossier

This package is designed for the public profile repository named exactly `KrishanthG` under the `KrishanthG` account. GitHub displays the profile README when the public repository name matches the username and contains a root `README.md`.

## Install

1. Download and extract this package.
2. Upload the contents of this folder to the root of `https://github.com/KrishanthG/KrishanthG`.
3. Commit `README.md`, `cards/`, `data/`, `scripts/`, `.github/`, `assets/`, `SEO.md`, and this file.
4. In repository Settings → Actions → General → Workflow permissions, allow read and write permissions.
5. Open Actions → Render profile dossier → Run workflow.

## Customize

Edit `data/profile.json` for the hero text, project cards, education, experience, skills and links. Run `python scripts/render_cards.py` to regenerate SVG cards and README.

The portrait dot-grid data is stored in `data/portrait.json`. The source image is `assets/krishanth-halftone.png`.

## SEO

Use the repository description and topics listed in `SEO.md`. GitHub profile READMEs do not expose a dependable custom meta-description field. The README therefore includes a natural-language summary and relevant technical terms without keyword stuffing.

## Local rendering

Requires Python 3.9+. The renderer uses only the Python standard library:

```bash
python scripts/render_cards.py
```

The contribution refresh runs in GitHub Actions using its built-in `GITHUB_TOKEN`. If the API is unavailable, the previous contribution snapshot is retained.
