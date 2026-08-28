# Architecture

LuxeFlow AI v2 is a FastAPI application serving a static SPA.

```
Browser SPA  →  /api/*  →  services  →  SQLite + storage/
                 /static  →  CSS, JS, brand
                 /media   →  uploads & rendered audio
```

## Layers

- **Presentation** — `app/templates/index.html`, `app/static/js/app.js`
- **HTTP** — `app/web/server.py`
- **Domain** — `app/services/*` (queue, dashboard, AI, audio, YouTube, analytics, settings)
- **AI** — `app/ai/*` Gemini client + prompt builder + atelier fallback
- **Data** — SQLite at `storage/luxeflow.db` (WAL, thread lock)

## Pipeline

1. Script (Gemini or atelier)
2. Voice render (`edge-tts` neural voices)
3. Queue item with metadata
4. Publish (YouTube Data API or demo seal)
