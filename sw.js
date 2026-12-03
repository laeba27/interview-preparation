/* ===== Offline support (service worker) =====
 *
 * 1. Every page you open is saved, and served from the network first, so you
 *    always see the latest version online and the saved copy offline.
 * 2. In the background it also "crawls" the site: starts at index.html,
 *    follows every same-site link, and saves each page plus its CSS/JS/icons.
 *    So all notes work offline after one visit, even pages never opened.
 * 3. The crawl re-runs at most every 12 hours (or when asked from the home
 *    page). Unchanged files come back as cheap 304s.
 *
 * No list of pages to maintain: new pages are picked up automatically as long
 * as some page links to them.
 */

const CACHE = "prep-offline-v1";
const META = "__offline-meta";                 // stores the last crawl time
const RECRAWL_MS = 12 * 60 * 60 * 1000;
const NETWORK_TIMEOUT_MS = 4000;               // slow network → use the saved copy
const SKIP = /^(api|personal)\//;              // never cache these folders
const ASSET = /\.(html|css|js|png|svg|ico|webmanifest|json)$/i;

const ROOT = new URL("./", self.location).href; // the folder sw.js lives in

/* ---------- helpers ---------- */

// One cache key per file: no query string or hash, and "/" means "/index.html".
function keyFor(url) {
  const u = new URL(url);
  u.hash = ""; u.search = "";
  if (u.pathname.endsWith("/")) u.pathname += "index.html";
  return u.href;
}

function inScope(url) {
  if (!url.startsWith(ROOT)) return false;
  return !SKIP.test(url.slice(ROOT.length));
}

function withTimeout(promise, ms) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => reject(new Error("timeout")), ms);
    promise.then(v => { clearTimeout(t); resolve(v); }, e => { clearTimeout(t); reject(e); });
  });
}

async function broadcast(msg) {
  const all = await self.clients.matchAll({ includeUncontrolled: true });
  all.forEach(c => c.postMessage(msg));
}

/* ---------- install / activate ---------- */

self.addEventListener("install", event => {
  // Save the home page and shared files right away; the rest comes from the crawl.
  event.waitUntil(
    caches.open(CACHE)
      .then(c => c.addAll(["index.html", "assets/notes.css", "assets/notes.js", "assets/offline.js"]))
      .catch(() => {})
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const names = await caches.keys();
    await Promise.all(names.filter(n => n.startsWith("prep-offline-") && n !== CACHE)
                           .map(n => caches.delete(n)));
    await self.clients.claim();
  })());
  event.waitUntil(crawl(false));
});

/* ---------- serving requests: network first, saved copy as fallback ---------- */

self.addEventListener("fetch", event => {
  const req = event.request;
  if (req.method !== "GET" || !inScope(req.url)) return;   // API calls, other sites: untouched

  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const key = keyFor(req.url);
    const saved = await cache.match(key);

    const network = fetch(req).then(res => {
      if (res.ok && res.type === "basic") cache.put(key, res.clone());
      return res;
    });

    try {
      // Only race the clock when there's a saved copy to fall back to.
      return saved ? await withTimeout(network, NETWORK_TIMEOUT_MS) : await network;
    } catch (e) {
      if (saved) return saved;
      if (req.mode === "navigate") return offlinePage();
      throw e;
    }
  })());
});

function offlinePage() {
  const html = `<!DOCTYPE html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Offline</title><body style="font:16px/1.6 system-ui,sans-serif;max-width:520px;margin:15vh auto;padding:0 20px;color:#1f2328">
<h1 style="font-size:22px">You're offline</h1>
<p>This page hasn't been saved on this device yet. Pages save automatically after you open the site once with internet.</p>
<p><a href="${ROOT}index.html" style="color:#2f6f4e">Go to the home page</a></p></body>`;
  return new Response(html, { headers: { "Content-Type": "text/html; charset=utf-8" } });
}

/* ---------- background crawl: save the whole site ---------- */

let crawling = null;

// Links in real tags only (code examples are escaped as &lt;script ... so they don't match).
// Also data-* attributes, e.g. the home page's data-problems="practice/....html".
const TAG_RE = /<(?:a|link|script|img)\b[^>]*>/gi;
const ATTR_RE = /\s(?:href|src|data-[\w-]+)\s*=\s*["']([^"'#?\s]+)/gi;
const linksIn = html => [...html.matchAll(TAG_RE)]
  .flatMap(t => [...t[0].matchAll(ATTR_RE)].map(a => a[1]));

async function crawl(force) {
  if (crawling) return crawling;
  crawling = (async () => {
    const cache = await caches.open(CACHE);
    if (!force) {
      const meta = await cache.match(META);
      const last = meta ? Number(await meta.text()) : 0;
      if (Date.now() - last < RECRAWL_MS) {
        broadcast({ type: "offline-ready", pages: 0, skipped: true });
        return;
      }
    }

    const seen = new Set();
    const queue = [ROOT + "index.html", ROOT + "manifest.webmanifest"];
    let pages = 0, failed = 0;

    async function visit(url) {
      try {
        const res = await fetch(url, { cache: "no-cache", credentials: "same-origin" });
        if (!res.ok) { failed++; return; }
        await cache.put(url, res.clone());
        if (url.endsWith(".html")) {
          pages++;
          const text = await res.text();
          for (const link of linksIn(text)) {
            let next;
            try { next = keyFor(new URL(link, url).href); } catch (e) { continue; }
            if (inScope(next) && ASSET.test(new URL(next).pathname) && !seen.has(next)) {
              seen.add(next); queue.push(next);
            }
          }
          if (pages % 10 === 0) broadcast({ type: "offline-progress", pages });
        }
      } catch (e) { failed++; }
    }

    queue.forEach(u => seen.add(u));
    // 6 downloads at a time; pages found along the way join the queue.
    await new Promise(resolve => {
      let active = 0;
      const pump = () => {
        while (active < 6 && queue.length) {
          active++;
          visit(queue.shift()).finally(() => { active--; pump(); });
        }
        if (active === 0 && queue.length === 0) resolve();
      };
      pump();
    });

    if (pages > 0 && failed < pages) {
      await cache.put(META, new Response(String(Date.now())));
    }
    broadcast({ type: "offline-ready", pages, failed, at: Date.now() });
  })().finally(() => { crawling = null; });
  return crawling;
}

/* ---------- messages from pages ---------- */

self.addEventListener("message", event => {
  const msg = event.data || {};
  if (msg.type === "sync") event.waitUntil(crawl(!!msg.force));
  if (msg.type === "status") {
    event.waitUntil((async () => {
      const cache = await caches.open(CACHE);
      const keys = await cache.keys();
      const pages = keys.filter(r => r.url.endsWith(".html")).length;
      const meta = await cache.match(META);
      const at = meta ? Number(await meta.text()) : 0;
      event.source && event.source.postMessage({ type: "offline-status", pages, at, crawling: !!crawling });
    })());
  }
});
