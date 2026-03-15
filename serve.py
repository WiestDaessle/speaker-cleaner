#!/usr/bin/env -S uv run python
"""Serve Speaker Cleaner. Run: uv run python serve.py [--port 8000]"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

APP_DIR = Path(__file__).resolve().parent
INDEX = APP_DIR / "index.html"
DOCS = APP_DIR / "docs.html"

app = FastAPI(title="Speaker Cleaner")


@app.get("/")
async def root():
    if INDEX.is_file():
        return FileResponse(INDEX)
    return {"error": "index.html not found", "cwd": str(APP_DIR)}


@app.get("/docs")
@app.get("/docs.html")
async def docs():
    if DOCS.is_file():
        return FileResponse(DOCS)
    return {"error": "docs.html not found", "cwd": str(APP_DIR)}


def main():
    import uvicorn
    import argparse as ap
    p = ap.ArgumentParser(description="Serve Speaker Cleaner")
    p.add_argument("--port", "-p", type=int, default=8000, help="Port (default: 8000)")
    args = p.parse_args()
    uvicorn.run(app, host="0.0.0.0", port=args.port)


if __name__ == "__main__":
    main()
