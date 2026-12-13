# Upstream

Vendored copy of Open Capture, pinned so updates are deliberate.

- Source: https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture
- Commit: `8d0e5935981dc6f65842d5c6c734ce42f6e47c75` (2026-12-11)
- License: MIT (see `LICENSE`), copyright Open Capture Contributors
- Local changes: none

## Before relying on it

Run `npm test` (needs Node >= 22 and ffmpeg) and try it on a scratch repo first.
Keep its approval gate on: nothing should be posted to a PR before you review the draft.

## Updating

```bash
git clone --depth 1 https://github.com/Shubhamsaboo/awesome-llm-apps /tmp/alla
rm -rf plugins/open-capture && cp -a /tmp/alla/plugins/open-capture plugins/open-capture
# restore this file, update the commit above, review the diff, then commit
```
