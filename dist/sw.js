// Airplane Mode service worker: makes the installed web app open with no connection at all.
// tools/build.js copies this file into dist/ and replaces __VERSION__ with a hash of the build, so every
// release changes this file and phones pick it up the next time the app is opened, or brought back to the front, with a connection.
//
// install   pre-caches the whole app (it is one HTML file plus the manifest and icons) into its own
//           versioned cache, then takes over straight away. Saved flights live in localStorage, not here,
//           so a new build never loses anyone's progress.
// activate  deletes older airplanemode-* caches only. Other apps on the same github.io address (Gate Rush)
//           keep theirs.
// fetch     the app's own files come from the cache first, so a refresh at 37,000 feet still works.
//           The space pictures and films (space/) live in a cache of their own that outlasts app updates: their
//           names carry a hash, the page fetches them (src/js/space-art.js), and this worker answers from there.
//           Google Fonts and the AI library are cached the first time they load and reused offline.
//           Anything else goes to the network (the AI model keeps its own storage).
'use strict';

const VERSION = 'ba7a7c5f7fc96';
const PREFIX = 'airplanemode-';
const APP_CACHE = PREFIX + VERSION;
const FONT_CACHE = PREFIX + 'fonts';
const VENDOR_CACHE = PREFIX + 'vendor'; // the pinned AI library; its URL has the version, so it never changes
const ART_CACHE = PREFIX + 'art';       // the space pictures and films; the page removes the ones it no longer needs
const ART_FIRST = ["./space/t_harbor.209b4f98.webp","./space/t_elsewhere.0d0a0a5e.webp"];                   // tools/build.js lists the start screen's pictures here
const PRECACHE = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png',
  './icons/icon-maskable-192.png', './icons/icon-maskable-512.png', './icons/apple-touch-icon.png', './icons/favicon-32.png'];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(APP_CACHE)
      .then(cache => cache.addAll(PRECACHE.map(url => new Request(url, { cache: 'reload' }))))
      // The start screen's pictures come along when they can. A slow or broken download never holds up the app.
      .then(() => caches.open(ART_CACHE)
        .then(cache => Promise.all(ART_FIRST.map(url => cache.match(url).then(hit => hit || cache.add(url)))))
        .catch(() => {}))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith(PREFIX) && ![APP_CACHE, FONT_CACHE, VENDOR_CACHE, ART_CACHE].includes(k)).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// A space picture: the saved copy, or the network (and keep it), or an older copy of the same picture.
async function art(req, url) {
  const cache = await caches.open(ART_CACHE), hit = await cache.match(url.href);
  if (hit) return hit;
  let res = null, err = null;
  try { res = await fetch(req); } catch (e) { err = e; }
  if (res && res.status === 200) { cache.put(url.href, res.clone()).catch(() => {}); return res; }
  const stem = url.pathname.replace(/\.[0-9a-f]{8}\.\w+$/, '.');
  const old = (await cache.keys()).find(k => new URL(k.url).pathname.startsWith(stem));
  if (old) return cache.match(old);
  if (res) return res;
  throw err;
}

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  if (url.origin === self.location.origin) {
    // Every page of the app is the same single file, whatever query or hash it carries.
    if (req.mode === 'navigate') {
      event.respondWith(caches.match('./index.html', { cacheName: APP_CACHE }).then(hit => hit || fetch(req)));
      return;
    }
    if (url.pathname.startsWith(new URL('./space/', self.registration.scope).pathname)) { event.respondWith(art(req, url)); return; }
    event.respondWith(caches.match(req, { cacheName: APP_CACHE, ignoreSearch: true }).then(hit => hit || fetch(req)));
    return;
  }

  // The AI library (loaded only when AI replies are on) is kept so it loads offline. The model itself is
  // stored by the library in its own caches, which this worker never touches.
  if (url.hostname === 'cdn.jsdelivr.net' && url.pathname.startsWith('/npm/@mlc-ai/web-llm@')) {
    event.respondWith(caches.open(VENDOR_CACHE).then(cache => cache.match(req).then(hit => hit ||
      fetch(req).then(res => { if (res && res.ok) cache.put(req, res.clone()); return res; }))));
    return;
  }

  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    // Stale-while-revalidate: use the saved font at once, refresh it in the background when online.
    event.respondWith(caches.open(FONT_CACHE).then(cache => cache.match(req).then(hit => {
      const fresh = fetch(req).then(res => { if (res && (res.ok || res.type === 'opaque')) cache.put(req, res.clone()); return res; }).catch(() => hit);
      return hit || fresh;
    })));
  }
});
