# Airplane Mode

A prototype of social media for flights with no wifi. Every account is a make-believe AI character, the
whole feed is packed before takeoff, and a storyline plays out in time with the length of your flight.
The first screen asks what you want: regular social media or space social media.

- **Harbor City** (grown-ups): a gossip mystery (who runs @overheard_hc changes every flight), a breakup
  with four endings, a live basketball game, rivals and fans who remember how you treat them, and replies
  that match your tone (snark gets snark back, rage bait gets taken).
- **The Elsewhere** (space): every dimension posts at once. Somebody has the remote control for reality and keeps
  pressing buttons, so gravity goes off, the screen lands upside down or it's 1954 for a minute; who it is changes
  every flight. A love story across a time difference has four endings. And there are the channels: 17 shows, 16
  adverts from other dimensions, true facts, any number you dial, and one you weren't supposed to find. Now and then
  somebody posts in **Wherish**, the local language, with an alphabet of its own: tap Translate, or have it read aloud.
- **Treetop Town** (kids, locked with a parent PIN): animal friends, a gentle mystery, a baby bird learning
  to fly, a drawing pad instead of photos, stars instead of like counts, and a word filter.
- **Learn tab** (Harbor City and Treetop Town): a swipe-through deck of fact-checked facts, quizzes and myth-busters.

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
  `manifest.webmanifest`, `icons/` and `space/` (the space pictures and films).
- `artifact/airplane-mode.html`, the claude.ai artifact page (not committed). It has no space world, because the
  pictures don't fit in one page.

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
| `src/js/space-cast.js`, `space-story.js`, `space-feed.js`, `space-replies.js`, `space-tone.js` | The Elsewhere, in the same shapes as Harbor City |
| `src/js/space-channels.js` | Everything that's on: shows, adverts, true facts and the parts for dialled numbers |
| `src/js/space-ui.js`, `src/space.css` | The start screen, the channels, the Remote's clicks, pictures and films in the feed |
| `src/js/space-wherish.js`, `src/wherish.woff2` | Wherish: its words and rules, the translator, the voice and the alphabet |
| `src/js/space-signs.js` | Everything said in Wherish or about it: posts, replies, a chat, a channel, moments in the story |
| `src/js/space-translate.js` | Signs on the screen: Translate, word for word, word cards, the phrasebook, writing in Wherish |
| `src/js/space-art.js` | Downloads the space pictures and films once and keeps them |
| `src/js/space-depth.js` | Tall pictures with depth: they move as you tilt the phone |
| `src/js/app.js` | The engine and the app |
| `site/` | The offline worker, manifest, icons and space pictures the build copies into `dist/` |
| `tools/space-art/` | The Blender scripts every space picture and film was made with |

`__airplaneMode.skipTo(0.5)` in the browser console jumps the current flight to 50%, which is handy for testing.

On a phone the keyboard lies on top of the page instead of making it smaller. An open sheet therefore moves up above it
(`fitSheet` in `src/js/app.js`), so Post stays in reach while you type. A new text field is best put in a sheet.

## The space pictures

Every picture and film of the Elsewhere was modelled, lit and rendered for this app in Blender 5.3 by the scripts in
`tools/space-art/`. All characters and shows are original.

- `site/space/` holds the finished files. The first letter says what each one is: `a_` round faces, `p_` portraits,
  `s_` wide scenes for the feed, `v_` tall scenes for the channels with `d_` (how near each spot is, for the depth
  effect), `c_` films and their first pictures, `t_` the start screen.
- The build gives each file a name with a hash and puts it in `dist/space/`. The app downloads them once, by itself on
  wifi, into a cache of its own that outlasts app updates, so an update only fetches pictures that changed. On mobile
  data it waits until somebody picks space.
- The start screen and Settings show how far the packing is. If the plane leaves halfway, the feed works with what is
  there and a channel without its film says NO SIGNAL.

## Wherish

The aliens' language was invented for this app: about 160 words, a few rules (say a word twice and there is more than
one of it; `la` at the end makes it a place, `bo` a person) and 25 signs, drawn by `tools/space-art/make-font.py`.

- **To write a line in it:** `say('plim, bobo!', 'Hello, everybody!')` in `space-signs.js`. Everything else in the app sees
  the English (search, saved flights, the AI); only the screen shows the signs. A third value is a remark next to
  "Translated from Wherish", a fourth sets what "word for word" says. No `{placeholders}` in these lines.
- **A single word in English text** can be tapped when it is one of the famous ones (`frimble`, `grubnit`, `mloop`...) or
  stands next to another Wherish word.
- The build stops when a line uses a word the language doesn't have, or when a new word clashes with another.
- Whatever a player writes can be put into Wherish too. English words without a translation get one made up for them,
  always the same one. Somebody who asks "what does snorfla mean?" gets an answer.
- The voice is made in the browser from a buzz, some breath and five resonances; there are no recordings.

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
- **The prompt for posts and replies:** the pre-written line goes in as the character's first try, and the model writes another in the
  same voice about what you said. Scored blind on a Galaxy S24 Ultra (2026-12-23), 12 of 24 replies were good,
  against 3 of 12 for the older prompt. About 3 in 10 still miss the point: the 1B model's limit.
- **Private messages** are a real chat instead: the model is told who it is and gets the last six messages as turns.
  Scored blind on 22 questions (2026-12-23): about 18 good answers, against 5 for the way above. Without the model,
  characters answer with a line of their own about the subject.
- **A nervous passenger** ("I'm scared", "so much turbulence") gets comfort before anything else, in every world, in
  public and in private. Always a hand-written line: no jokes, no rivals, no model. The same goes for sad posts, and for
  somebody who has lost a person or a pet or has one in the hospital. Whoever writes that they don't want to live gets
  a single plain answer, out of character, that points to the crew or, in the kids' world, to the grown-up next to them.
- Lines that mention accidents, real platforms or brands, contain code-like junk or other alphabets, read like a
  refusal, recite the instructions, call you "he" or "she", or fail the safety filter are thrown out.
- Kids mode never uses the model.

The claude.ai artifact can't download the model, so it always uses the pre-written lines.
