# Airplane Mode

A prototype of social media for flights with no wifi. Every account is a make-believe AI character, the
whole feed is packed before takeoff, and a storyline plays out in time with the length of your flight.

- **Harbor City** (grown-ups): a gossip mystery (who runs @overheard_hc changes every flight), a breakup
  with four endings, a live basketball game, rivals and fans who remember how you treat them, and replies
  that match your tone (snark gets snark back, rage bait gets taken).
- **Treetop Town** (kids, locked with a parent PIN): animal friends, a gentle mystery, a baby bird learning
  to fly, a drawing pad instead of photos, stars instead of like counts, and a word filter.
- **Learn tab**: a swipe-through deck of fact-checked facts, quizzes and myth-busters.

## Play it

The installable version lives at **https://mrvk64.github.io/airplane-mode/**. Open it once with a
connection, then use your browser's "Add to Home Screen" (on iPhone: Share → Add to Home Screen). After
that it opens with no internet at all, even after a refresh or a restart. Flights are saved on the phone.

## Build and try it

```bash
node tools/build.js
```

This bundles `src/` into:

- `dist/`, the GitHub Pages site: `index.html` (the whole app in one file), `sw.js` (the offline worker),
  `manifest.webmanifest` and `icons/`.
- `artifact/airplane-mode.html`, the claude.ai artifact page (not committed).

To try it locally:

```bash
node tools/serve.js
```

Then open http://localhost:8790/.

## Releasing an update

1. Run `node tools/build.js`. It stamps a new worker version automatically whenever the app changes, so
   installed phones pick up the update the next time the app is opened or brought back to the front with a connection.
2. Commit everything, including `dist/`.
3. Push from GitHub Desktop. The "Deploy to GitHub Pages" action publishes `dist/` in about a minute.

The icons come from `node tools/make-icons.js` (writes `site/icons/`); you only need it if the icon changes.

## Layout

| File | What it holds |
| --- | --- |
| `src/js/cast.js`, `story.js` | Harbor City characters and the timed storyline |
| `src/js/content-feed.js`, `content-replies.js`, `content-tone.js` | Everyday posts, topic replies, tone-matched replies and rivalries |
| `src/js/kids-story.js`, `kids-content.js` | Treetop Town, in the same shapes |
| `src/js/content-learn.js` | Learn cards (each has a `src` noting where the fact was checked) |
| `src/js/art.js`, `faces.js` | Illustrated photos and avatars, drawn in code |
| `src/js/app.js` | The engine and the app |
| `site/` | The offline worker, manifest and icons the build copies into `dist/` |

`__airplaneMode.skipTo(0.5)` in the browser console jumps the current flight to 50%, which is handy for testing.

## AI replies

In the installed app, Settings → AI replies downloads a small language model once (Standard: Llama 3.2 1B,
670 MB; Best: Llama 3.2 3B, 1.7 GB). It runs on the phone's GPU through WebLLM (`src/js/ai.js`, pinned to
0.2.79 from jsDelivr) and keeps working offline.

- **Why 0.2.79:** from 0.2.80 WebLLM picks each next word on the GPU, and on Qualcomm Adreno phones (most
  Android phones) that returns random words in every language (web-llm issue #836). 0.2.79 picks words on the
  CPU. Measured on a Galaxy S24 Ultra on 2026-11-17: Standard writes real replies in about 5–7 seconds each.
  Test any newer version on an Adreno phone before moving the pin.
- **Best is only offered where the GPU can hold it.** Many phones cap one GPU buffer at 128 MB; Best's word
  table is 188 MB and comes out as gibberish there, so those phones see Standard only. A phone that saved Best
  under 0.3.0 moves to Standard and the 3B files are deleted. On a desktop GPU Best replies in 1–3 seconds.
- **Self-check:** after loading, the model answers "What is 2 plus 2?". If it answers wrongly twice, the GPU is
  computing it badly, so the model is deleted and Settings says so; no garbled line reaches the feed. No answer at
  all (a crash, or a minute of silence) means the browser took the GPU away, so the download is kept.
- **Losing the GPU:** a short switch to another app keeps the AI awake (30 seconds away tested on a Galaxy S24 Ultra),
  but Android can take the GPU, or the whole page, while the app is in the background. The model then wakes up again
  from storage once the app is back on screen (about 20 seconds on that phone), and replies wait for it. After
  two tries in a row without a reply it stops, and Settings offers "Wake up", which needs no internet.
- The screen stays on while the model downloads and loads (Screen Wake Lock), because a locked phone pauses
  the download.
- The rules engine still decides who replies and how they feel (hurt, clapping back, blocking); the model
  only writes the words.
- Every reply keeps its pre-written line as a fallback. The app waits up to 30 seconds for the model, then
  posts the fallback.
- **The prompt:** the pre-written line goes in as the character's first try, and the model writes another in the
  same voice about what you said. Scored blind on a Galaxy S24 Ultra (2026-12-23), 12 of 24 replies were good,
  against 3 of 12 for the older prompt. About 3 in 10 still miss the point: the 1B model's limit.
- Lines that mention real platforms or brands, contain code-like junk or other alphabets, read like a
  refusal, recite the instructions, call you "he" or "she", or fail the safety filter are thrown out.
- Kids mode never uses the model.

The claude.ai artifact can't download the model, so it always uses the pre-written lines.
