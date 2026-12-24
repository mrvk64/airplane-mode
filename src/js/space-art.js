// Airplane Mode: the space pictures and films. They are far too big to live inside the page, so tools/build.js puts
// them next to it (dist/space/, hashed names) and writes the list into AM.SPACE_ART. This module fetches them once,
// on wifi, into a cache that outlasts app updates; from then on Space needs no connection at all.
// AM.Pack is null where there is nothing to pack (the claude.ai page), and Space is not offered there.
window.AM = window.AM || {};

(function () {
  const A = AM.SPACE_ART;
  if (!A) { AM.Pack = null; return; }
  const CACHE = 'airplanemode-art', names = Object.keys(A.files), listeners = [], films = new Map();
  const canCache = typeof caches !== 'undefined' && /^https?:$/.test(location.protocol);
  const abs = n => new URL(A.base + A.files[n], location.href).href;

  const P = AM.Pack = {
    state: 'idle',     // idle, packing, paused (lost the connection), waiting (not on wifi), ready
    got: {}, bytes: 0, total: A.total,
    on(fn) { listeners.push(fn); },
    known: n => !!A.files[n],
    url: n => (A.files[n] ? A.base + A.files[n] : ''),
    percent: () => Math.min(99, Math.floor((P.bytes / P.total) * 100)),
    megabytes: () => Math.max(1, Math.round(P.total / 1048576)),
    ready: () => P.state === 'ready',
    check, start, auto, film
  };
  const say = () => listeners.forEach(fn => { try { fn(P); } catch (e) { /* a listener's trouble is its own */ } });
  const mark = n => { if (!P.got[n]) { P.got[n] = 1; P.bytes += A.sizes[n]; } };

  // What is already on this phone?
  async function check() {
    if (!canCache) return false;
    const c = await caches.open(CACHE), have = new Set((await c.keys()).map(k => k.url));
    P.got = {}; P.bytes = 0;
    names.forEach(n => { if (have.has(abs(n))) mark(n); });
    const all = names.every(n => P.got[n]);
    if (all) { P.state = 'ready'; tidy(c); }
    say();
    return all;
  }
  // Pictures from older versions go only once the new set is complete, so there is always something to show.
  async function tidy(c) {
    const keep = new Set(names.map(abs));
    for (const k of await c.keys()) if (!keep.has(k.url)) await c.delete(k);
  }
  const metered = () => { const n = navigator.connection; return !!n && (n.saveData || n.type === 'cellular'); };

  // Called once the app is up: carry on packing by itself on wifi, otherwise wait until the player picks Space.
  async function auto() {
    try {
      if (await check()) return;
      if (navigator.onLine === false) P.state = 'paused';
      else if (metered()) P.state = 'waiting';
      else { start(); return; }
      say();
    } catch (e) { P.state = 'paused'; say(); }
  }
  let running = null;
  function start() {
    if (!canCache || P.state === 'ready') return Promise.resolve(P.ready());
    if (!running) running = run().finally(() => { running = null; });
    return running;
  }
  async function run() {
    P.state = 'packing'; say();
    try {
      if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
      // Faces and backdrops first, films last: if the plane leaves halfway, the feed is what made it on board.
      const rank = n => (/\.mp4$/.test(n) ? 3 : /^(t_|wall|a_)/.test(n) ? 0 : /^s_/.test(n) ? 1 : 2);
      const c = await caches.open(CACHE), todo = names.filter(n => !P.got[n]).sort((a, b) => rank(a) - rank(b));
      let lost = 0;
      const worker = async () => {
        while (todo.length && lost < 3) {
          const n = todo.shift();
          try {
            let hit = await c.match(abs(n));
            if (!hit) {
              const res = await fetch(abs(n));
              if (res.status !== 200) throw new Error('status ' + res.status);
              await c.put(abs(n), res);
            }
            mark(n); say();
          } catch (e) { lost++; todo.push(n); }
        }
      };
      await Promise.all([worker(), worker(), worker(), worker()]);
      if (names.every(n => P.got[n])) { P.state = 'ready'; tidy(c); } else P.state = 'paused';
    } catch (e) { P.state = 'paused'; }
    say();
    return P.ready();
  }
  if (canCache) window.addEventListener('online', () => { if (P.state === 'paused' && !metered()) start(); });

  // Films play from memory: a <video> asks for pieces of a file, which a cache can't answer. A few are kept ready.
  function film(n) {
    if (!A.files[n]) return Promise.resolve('');
    if (films.has(n)) { const f = films.get(n); films.delete(n); films.set(n, f); return f; }
    const f = (async () => {
      if (!canCache) return P.url(n);
      const c = await caches.open(CACHE);
      let hit = await c.match(abs(n));
      if (!hit) {
        const res = await fetch(abs(n));
        if (res.status !== 200) throw new Error('status ' + res.status);
        c.put(abs(n), res.clone()).then(() => { mark(n); say(); }).catch(() => {});
        hit = res;
      }
      return URL.createObjectURL(await hit.blob());
    })();
    films.set(n, f);
    f.catch(() => films.delete(n));
    if (films.size > 8) {
      const [old, u] = films.entries().next().value;
      films.delete(old);
      u.then(x => { if (x.startsWith('blob:')) setTimeout(() => URL.revokeObjectURL(x), 4000); }).catch(() => {});
    }
    return f;
  }
})();
