# AI-Powered Script Writer

This project gives you a simple web UI to generate movie/TV scripts from a single word.
Two modes are provided:

1. **Server mode (recommended)** — Use the Flask backend which proxies requests to OpenAI's API.
   - Keeps your API key secret.
   - Run locally or deploy to a server (e.g., Render, Heroku).
2. **Static mode (GitHub Pages)** — Client-side generator without real AI, useful for demo or GitHub Pages.
   - No API key required, but output is rule/template-based (not true AI).
   - If you want real AI on GitHub Pages, consider using a serverless function (Netlify/Cloudflare) to keep keys secret.

## Files
- `index.html` — Frontend UI (works with both modes).
- `static/styles.css` — Styling.
- `static/script.js` — Frontend logic: talks to `/generate` (server) or falls back to client generator.
- `app.py` — Optional Flask backend that calls OpenAI (server mode).
- `requirements.txt` — Python dependencies for server mode.
- `LICENSE` — MIT license.

## Quick start (server mode)
1. Create a Python virtual environment and install deps:
   ```
   python -m venv venv
   source venv/bin/activate      # macOS/Linux
   venv\Scripts\activate       # Windows
   pip install -r requirements.txt
   ```
2. Set your OpenAI API key:
   ```
   export OPENAI_API_KEY="sk-..."
   # Windows PowerShell:
   # $env:OPENAI_API_KEY = "sk-..."
   ```
3. Run the server:
   ```
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Quick start (GitHub Pages / static demo)
- You can host the `index.html` (and `static/` folder) on GitHub Pages.
- The page will use a built-in template generator (not real AI) unless connected to a server backend.

## Security note
- **Never** embed your OpenAI API key into a public GitHub Pages site. Always proxy requests through a backend or serverless function.
