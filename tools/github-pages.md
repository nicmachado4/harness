# GitHub Pages for standalone sites

- Kind: tool
- Use: plain static pages, no framework, opening straight into the piece.

## Known problem

GitHub's web upload can return HTTP 400 in a cloud browser. Workarounds that worked: small batches through the web editor, or base64 chunks plus a GitHub Actions step that unpacks them.

## What to test

Open the live URL with a plain load (no cache-buster in the URL). Fetch data files with a cache-buster in code so updates show immediately.
