# LuxeFlow AI

A luxury web atelier for **AI scripts, neural voiceovers, queueing, and publishing**.

LuxeFlow began as a desktop prototype. It is now a browser-native command center: dark-gold interface, real audio automation, and a production pipeline from idea to air.

## What you can do

- **Dashboard** — live house stats, system health, and the atelier journal
- **Audio Studio** — compose a spoken script, cast a neural voice, render MP3
- **Queue** — drag-and-drop video or audio, dress metadata, track status
- **Publishing** — push to YouTube when connected, or rehearse with demo publish
- **AI Lab** — titles, descriptions, hashtags, and scripts (Gemini when keyed, atelier fallback otherwise)
- **Analytics** — success cut, status mix, intake calendar
- **Settings & Logs** — keys, privacy defaults, YouTube session, rotating journal

## Run the web atelier

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000).

Copy `.env.example` to `.env` if you want a Gemini key. Without it, LuxeFlow still writes high-quality atelier copy.

Voice rendering prefers Microsoft neural voices (`edge-tts`). If that network is unavailable, the **Maison Analog** booth synthesizes a playable WAV so the studio never stalls.

Place `client_secret.json` in the project root to enable real YouTube OAuth. Until then, the release desk seals a labelled demo publish so the pipeline can be rehearsed end-to-end.

## Project layout

```
LuxeFlow_AI/
├── main.py                 # web entry
├── app/
│   ├── web/server.py       # FastAPI
│   ├── services/           # queue, AI, audio, YouTube, analytics
│   ├── static/             # CSS, JS, brand images
│   └── templates/          # SPA shell
├── storage/                # sqlite, uploads, rendered audio
└── logs/
```

## Version

v2.0.0 — Web atelier
