// Builds Airplane Mode.
//   artifact/airplane-mode.html  one self-contained page for claude.ai (the viewer adds the document skeleton).
//                                Harbor City and Treetop Town only: the space art is too big to go inside a page.
//   dist/                        the installable web app (GitHub Pages): the same page plus the space world, its
//                                pictures and films (dist/space/), the manifest, icons and the offline worker
// Usage: node tools/build.js
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.join(__dirname, '..');
const src = p => fs.readFileSync(path.join(root, 'src', p), 'utf8');
const crypto = require('crypto');
const JS_ALL = ['js/cast.js', 'js/content-feed.js', 'js/content-replies.js', 'js/content-tone.js', 'js/content-react.js', 'js/story.js', 'js/kids-story.js', 'js/kids-content.js', 'js/content-learn.js', 'js/art.js', 'js/faces.js', 'js/ai.js'];
const JS_SPACE = ['js/space-art.js', 'js/space-wherish.js', 'js/space-cast.js', 'js/space-story.js', 'js/space-feed.js', 'js/space-replies.js', 'js/space-tone.js', 'js/space-channels.js', 'js/space-signs.js', 'js/space-depth.js', 'js/space-translate.js', 'js/space-ui.js'];
const JS_APP = 'js/app.js';

// ---- the space pictures and films: hashed names, so a changed picture is a new file and an unchanged one is never fetched twice ----
// Order matters: the page packs them in this order (the start screen first, then faces, pictures, wallpaper, the
// channels' tall pictures v_ with their depths d_, films).
const ART_DIR = path.join(root, 'site', 'space');
const rank = n => ['t_', 'a_', 's_', 'w', 'p_', 'c_', 'd_', 'v_'].findIndex(x => n.startsWith(x)) * 2 + (n.endsWith('.mp4') ? 20 : 0);
const artFiles = fs.readdirSync(ART_DIR).filter(f => /\.(webp|mp4)$/.test(f)).sort((a, b) => rank(a) - rank(b) || a.localeCompare(b));
const ART = { base: 'space/', files: {}, sizes: {}, total: 0 };
artFiles.forEach(f => {
  const data = fs.readFileSync(path.join(ART_DIR, f)), ext = path.extname(f), stem = f.slice(0, -ext.length);
  const name = ext === '.mp4' ? stem + '.mp4' : stem; // c_gleeb is the still, c_gleeb.mp4 the film
  ART.files[name] = stem + '.' + crypto.createHash('sha256').update(data).digest('hex').slice(0, 8) + ext;
  ART.sizes[name] = data.length;
  ART.total += data.length;
});

// ---- check the content against the engine's rules before bundling ----
const sandbox = { window: {}, console };
sandbox.window = sandbox;
vm.createContext(sandbox);
JS_ALL.concat(JS_SPACE.filter(f => !/space-(art|ui|depth|translate)/.test(f))).forEach(f => vm.runInContext(src(f), sandbox, { filename: f }));
const AM = sandbox.AM;
const problems = [];
const ids = new Set(AM.CAST.map(c => c.id));
const scenes = new Set(AM.SCENES.concat(['bricks', 'oven', 'restaurant']));
AM.FEED.forEach(p => {
  if (!ids.has(p.by)) problems.push(`feed ${p.id}: unknown author ${p.by}`);
  if (p.scene && !scenes.has(p.scene)) problems.push(`feed ${p.id}: unknown scene ${p.scene}`);
  (p.replies || []).forEach(r => { if (!ids.has(r.by)) problems.push(`feed ${p.id}: unknown reply author ${r.by}`); });
});
const allStory = AM.STORY.backlog.concat(AM.STORY.beats.filter(b => b.post).map(b => b.post));
allStory.forEach(p => {
  if (p.by.charAt(0) !== '{' && !ids.has(p.by)) problems.push(`story ${p.id}: unknown author ${p.by}`);
  if (p.scene && !scenes.has(p.scene)) problems.push(`story ${p.id}: unknown scene ${p.scene}`);
  if (typeof p.text === 'object' && !p.variant) problems.push(`story ${p.id}: variant text without a variant key`);
});
AM.STORY.beats.filter(b => b.dm).forEach(b => { if (!AM.STORY.dms[b.dm]) problems.push(`beat dm ${b.dm} is not defined`); });
const voices = new Set(AM.VOICES);
Object.entries(AM.REPLIES.topics).forEach(([t, lines]) => lines.forEach(([tag]) => {
  if (!voices.has(tag) && !ids.has(tag)) problems.push(`replies ${t}: unknown tag ${tag}`);
}));
['followup', 'dm', 'dmHello'].forEach(k => AM.VOICES.forEach(v => { if (!(AM.REPLIES[k][v] || []).length) problems.push(`replies ${k}: no lines for ${v}`); }));
checkSpace(AM.SPACE);
if (problems.length) { console.error('Content problems:\n  ' + problems.join('\n  ')); process.exit(1); }

// The space world has no Harbor City in it, every picture it names exists, and every voice has something to say.
function checkSpace(X) {
  const bad = m => problems.push('space: ' + m);
  const here = new Set(X.CAST.map(c => c.id)), art = n => !!ART.files[n], voices_ = new Set(X.CAST.map(c => c.voice));
  X.CAST.forEach(c => { ['a_', 'p_'].forEach(k => { if (!art(k + c.id)) bad(`no picture ${k}${c.id}`); }); if (c.banner && !art('s_' + c.banner)) bad(`banner ${c.banner}`); });
  X.PLAYERS.forEach(p => { if (!art('a_' + p.id)) bad(`no picture for the player avatar ${p.id}`); });
  const seen = new Set();
  const post = (p, where) => {
    if (seen.has(p.id)) bad(`${where} ${p.id} is used twice`); seen.add(p.id);
    if (p.by.charAt(0) !== '{' && !here.has(p.by)) bad(`${where} ${p.id}: unknown author ${p.by}`);
    if (p.scene && !art('s_' + p.scene)) bad(`${where} ${p.id}: no picture ${p.scene}`);
    if (p.clip && !art('c_' + p.clip + '.mp4')) bad(`${where} ${p.id}: no film ${p.clip}`);
    if (typeof p.text === 'object' && !p.variant) bad(`${where} ${p.id}: variant text without a variant key`);
    (p.replies || []).forEach(r => { if (!here.has(r.by)) bad(`${where} ${p.id}: unknown reply author ${r.by}`); });
  };
  X.FEED.forEach(p => post(p, 'feed')); X.STORY.backlog.forEach(p => post(p, 'backlog')); X.STORY.beats.filter(b => b.post).forEach(b => post(b.post, 'story'));
  X.STORY.beats.filter(b => b.dm).forEach(b => { if (!X.STORY.dms[b.dm]) bad(`beat dm ${b.dm} is not defined`); });
  Object.values(X.STORY.dms).forEach(d => { if (!here.has(d.with)) bad(`dm with unknown ${d.with}`); });
  const tagged = (lines, where) => { if (!lines || !lines.length) bad(`${where} is empty`); (lines || []).forEach(l => { if (!Array.isArray(l) || (!voices_.has(l[0]) && !here.has(l[0]))) bad(`${where}: unknown tag in ${JSON.stringify(l).slice(0, 70)}`); }); };
  Object.keys(AM.REPLIES.topics).concat('space', 'wherish', 'accent').forEach(t => tagged(X.REPLIES.topics[t], 'replies ' + t));
  tagged(X.REPLIES.generic, 'generic');
  ['snark', 'rage', 'unbothered', 'pileon', 'insult', 'nice', 'exit', 'makeup', 'rivalReply', 'friendReply', 'subtweet', 'shoutout', 'bait'].forEach(k => tagged(X.TONE[k], 'tone ' + k));
  X.TONE.escalate.forEach((l, i) => tagged(l, 'escalate ' + i)); Object.entries(X.TONE.echo).forEach(([k, l]) => tagged(l, 'echo ' + k));
  ['hurt', 'deflect', 'formal', 'pr'].forEach(k => tagged(X.REACT[k], 'react ' + k));
  voices_.forEach(v => {
    ['followup', 'dm', 'dmHello'].forEach(k => { if (!(X.REPLIES[k][v] || []).length) bad(`${k}: no lines for ${v}`); });
    ['dmSnark', 'dmRage', 'dmNice'].forEach(k => { if (!(X.TONE[k][v] || []).length) bad(`${k}: no lines for ${v}`); });
    if (!X.REACT.style[v]) bad(`no reaction style for ${v}`);
  });
  const nums = new Set();
  const needTall = new Set(X.DIAL.scenes.concat(...X.CHANNELS.filter(c => !c.film).map(c => c.scenes || [c.scene || 'nebula'])));
  needTall.forEach(n => ['v_', 'd_'].forEach(k => { if (!art(k + n)) bad(`channels: no tall picture ${k + n}`); }));
  X.CHANNELS.forEach(c => { if (c.film && !art('c_' + c.film + '.mp4')) bad(`channel ${c.id}: no film ${c.film}`); if (c.scene && !art('s_' + c.scene)) bad(`channel ${c.id}: no picture ${c.scene}`);
    if (!c.scripts || !c.scripts.length) bad(`channel ${c.id} has no script`); if (nums.has(c.no)) bad(`channel number ${c.no} is used twice`); nums.add(c.no); });
  // Everything said in Wherish is made of its words (or somebody's name), and no two originals share a translation:
  // the translation is how an original is found again.
  const W = X.WHERISH, names = new Set(X.CAST.flatMap(c => c.name.toLowerCase().split(/[^a-z]+/).concat(c.id)).concat('pudding'));
  const word = w => W.gloss[w] || names.has(w) || (/mu$/.test(w) && (W.gloss[w.slice(0, -2)] || names.has(w.slice(0, -2))));
  const signs = wh => { if ((wh.match(/~/g) || []).length % 2) bad(`Wherish: a ~ is missing in "${wh}"`); (W.parts(wh).filter(x => x[1]).map(x => x[0]).join(' ').toLowerCase().match(/[a-z]+/g) || []).forEach(w => { if (!word(w)) bad(`Wherish has no word "${w}": ${wh}`); }); };
  W.all().forEach(e => { signs(e.wh); if (/[{}]/.test(e.en)) bad(`Wherish: "${e.en}" would be filled in and then not found again`); });
  W.clash.forEach(en => bad(`Wherish: two originals for "${en}"`));
  X.CHANNELS.forEach(c => (c.scripts || []).forEach(l => l.forEach(x => { const t = Array.isArray(x) ? x[1] : x; if (t.includes('~')) signs(t); })));
  const all = JSON.stringify([X.CAST, X.FEED, X.REPLIES, X.TONE, X.REACT, X.CHANNELS, X.PLAYERS, X.STORY]).replace(X.STORY.world.startRegular, '');   // the start screen names the other world
  (all.match(/harbor city|overheard hc|\bferri'?s?\b|\bbiscuit\b|\bmoe'?s\b|rick and morty|\bmorty\b|interdimensional cable|portal gun|schwifty|plumbus|undefined/gi) || []).forEach(w => bad('should not mention ' + w));
}

// ---- bundle ----
const bundle = (files, before = '') => {
  const js = before + files.map(f => `/* ---- ${f} ---- */\n` + src(f)).join('\n');
  new vm.Script(js, { filename: 'bundle.js' }); // throws on a syntax error
  return js.replace(/<\/script/gi, '<\\/script');
};
// The alien alphabet is 3 KB, so it travels inside the styles.
const font = 'url(data:font/woff2;base64,' + fs.readFileSync(path.join(root, 'src', 'wherish.woff2')).toString('base64') + ')';
const css = src('app.css'), cssAll = css + '\n' + src('space.css').replace(/url\("wherish\.woff2"\)/g, font);
if (cssAll.split(font).length !== 3) { console.error('space.css: the Wherish font has to be named twice'); process.exit(1); }

const fonts = `<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&display=swap">`;
const body = js => `<div id="app"></div>\n<script>\n${js}\n</script>\n`;

const artifact = `<title>Airplane Mode</title>\n${fonts}\n<style>\n${css}\n</style>\n${body(bundle(JS_ALL.concat(JS_APP)))}`;

// The standalone page repeats the small reset the artifact viewer adds, so both behave the same. It is the
// installable web app: it links the manifest and registers the service worker (the artifact never does).
const standalone = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0D1830">
<meta name="description" content="Social media for when there's no wifi: a city of AI characters, a mystery and a feed timed to your flight.">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Airplane Mode">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>Airplane Mode</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
${fonts}
<style>
:root { color-scheme: light; padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }
body { margin: 0; font: 14px system-ui, sans-serif; }
img { max-width: 100%; }
[hidden] { display: none !important; }
</style>
<style>
${cssAll}
</style>
</head>
<body>
${body(bundle(JS_ALL.concat(JS_SPACE, JS_APP), `window.AM = window.AM || {};\nAM.SPACE_ART = ${JSON.stringify(ART)};\n`))}<script>if ('serviceWorker' in navigator && location.protocol.indexOf('http') === 0) { try { navigator.serviceWorker.register('sw.js').catch(function () {}); } catch (e) {} }</script>
</body>
</html>
`;

// ---- write the outputs ----
//   artifact/airplane-mode.html   the claude.ai artifact page (not deployed)
//   dist/                          the GitHub Pages site: index.html, sw.js, manifest, icons, space/
const out = (...p) => path.join(root, ...p);
fs.mkdirSync(out('artifact'), { recursive: true });
fs.writeFileSync(out('artifact', 'airplane-mode.html'), artifact);

fs.rmSync(out('dist'), { recursive: true, force: true });
fs.mkdirSync(out('dist', 'icons'), { recursive: true });
fs.writeFileSync(out('dist', 'index.html'), standalone);
fs.copyFileSync(out('site', 'manifest.webmanifest'), out('dist', 'manifest.webmanifest'));
const icons = fs.readdirSync(out('site', 'icons')).filter(f => f.endsWith('.png'));
icons.forEach(f => fs.copyFileSync(out('site', 'icons', f), out('dist', 'icons', f)));
// The worker's version is a hash of everything it caches, so each real change ships as a new worker.
const hash = crypto.createHash('sha256').update(standalone).update(fs.readFileSync(out('site', 'manifest.webmanifest')));
icons.forEach(f => hash.update(fs.readFileSync(out('site', 'icons', f))));
const version = 'b' + hash.digest('hex').slice(0, 12);
const sw = fs.readFileSync(out('site', 'sw.js'), 'utf8');
const precached = (sw.match(/'\.\/icons\/[^']+'/g) || []).map(s => s.slice(9, -1));
const missingIcons = precached.filter(f => !icons.includes(f));
if (missingIcons.length) { console.error('sw.js precaches icons that do not exist: ' + missingIcons.join(', ')); process.exit(1); }
const first = ['t_harbor', 't_elsewhere'].filter(n => ART.files[n]).map(n => './space/' + ART.files[n]);
if (!sw.includes('const ART_FIRST = [];')) { console.error('sw.js: ART_FIRST is gone'); process.exit(1); }
fs.writeFileSync(out('dist', 'sw.js'), sw.replace("const VERSION = '__VERSION__';", "const VERSION = '" + version + "';")
  .replace('const ART_FIRST = [];', 'const ART_FIRST = ' + JSON.stringify(first) + ';'));
fs.mkdirSync(out('dist', 'space'), { recursive: true });
artFiles.forEach(f => { const ext = path.extname(f), stem = f.slice(0, -ext.length); fs.copyFileSync(path.join(ART_DIR, f), out('dist', 'space', ART.files[ext === '.mp4' ? stem + '.mp4' : stem])); });

const kb = n => (Buffer.byteLength(n) / 1024).toFixed(0) + ' KB';
console.log(`Built artifact/airplane-mode.html (${kb(artifact)}) and the Pages site in dist/ (index.html ${kb(standalone)}, ${icons.length} icons, worker ${version}).`);
console.log(`Content: ${AM.CAST.length} accounts, ${AM.FEED.length} feed posts, ${allStory.length} story posts, ` +
  `${Object.values(AM.REPLIES.topics).reduce((a, l) => a + l.length, 0)} reply lines.`);
console.log(`Space: ${AM.SPACE.CAST.length} accounts, ${AM.SPACE.FEED.length} feed posts, ${AM.SPACE.STORY.backlog.length + AM.SPACE.STORY.beats.filter(b => b.post).length} story posts, ` +
  `${AM.SPACE.CHANNELS.length} channels, ${AM.SPACE.WHERISH.all().length} things said in Wherish, ${artFiles.length} pictures and films (${(ART.total / 1048576).toFixed(1)} MB).`);
