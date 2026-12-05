Re-render the PNGs from the repo root (needs Node and network for Google Fonts):

```bash
npm i --no-save playwright && npx playwright install chromium && node assets/src/render.mjs
```

Set `CHROME=/path/to/chrome` to use a browser you already have.
