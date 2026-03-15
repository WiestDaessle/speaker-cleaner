# Speaker Cleaner

Web app to help remove water and dust from phone speakers using low-frequency tones (50–200 Hz). Works in the browser; no app install.

- **Static:** Open `index.html` in a browser, or host the folder on GitHub Pages / Netlify.
- **With server:** `uv run python serve.py` then open http://localhost:8000

## Quick start (FastAPI)

```bash
uv sync
uv run python serve.py
# Open http://localhost:8000
```

## Deploy

- **GitHub Pages (free, static):** Push this repo, then Settings → Pages → Deploy from branch. Share `https://<user>.github.io/<repo>/`.
- **Render / Railway / Fly.io:** Use the same repo; set start command to `uv run python serve.py` (or `python serve.py` with a venv that has fastapi+uvicorn).

## Docs

See [docs.html](docs.html) for references, caveats, and deployment notes.
