# Powder 400 — Render deployment

This folder is configured as a Render Static Site. It contains the browser page and the original WebAssembly runtime files.

## Deploy with Render Blueprint (recommended)

1. Upload this folder to a GitHub repository (the files must be at the repository root).
2. In Render, choose **New → Blueprint** and connect that repository.
3. Render detects `render.yaml`. Review the `powder400` static site and apply the Blueprint.
4. When deployment finishes, open the generated `*.onrender.com` URL.

The Blueprint publishes the current folder directly; no build step or Node.js installation is required. It also configures the two response headers required by this threaded WebAssembly build:

- `Cross-Origin-Opener-Policy: same-origin`
- `Cross-Origin-Embedder-Policy: require-corp`

Without both headers, browsers will not expose `SharedArrayBuffer`, and the game cannot start. The page checks for this and displays an error if the headers are missing.

## Deploy through the Render Dashboard instead

If creating the site manually, choose **New → Static Site**, connect the repository, set:

- **Build Command:** `echo "No build step required"`
- **Publish Directory:** `.`

Then open the site's **Settings → Headers** and add these rules, each with path `/*`:

| Header name | Value |
|---|---|
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `Cross-Origin-Embedder-Policy` | `require-corp` |
| `X-Content-Type-Options` | `nosniff` |

Save the headers and redeploy if needed.

## Files

- `index.html` — responsive game page and fullscreen control
- `powder.js` — Emscripten JavaScript runtime
- `powder.wasm` — compiled WebAssembly game
- `render.yaml` — Render Blueprint configuration
- `_headers`, `vercel.json` — configurations for other static hosts
- `serve-local.py` — local preview server

## Important online-service note

The original `serve-wasm.py` supplied in the archive warns that its connection to `powdertoy.co.uk` requires being served from that domain. Hosting this build on Render may therefore leave some official online features unavailable. This package does not alter the game's server endpoints or domain restrictions.

## Local preview

With Python 3 installed, run `python serve-local.py` from this folder and visit `http://127.0.0.1:8000`. Do not open `index.html` directly from the file manager.
