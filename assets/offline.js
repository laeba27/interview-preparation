/* ===== Offline support (page side) =====
 * Loaded by notes.js and timemgr.js, so every page gets it.
 * - Registers sw.js, which saves the whole site for offline reading.
 * - Adds the web-app manifest, so the site can be installed
 *   ("Install app" / "Add to Home Screen").
 * - Shows an "Offline" pill when there's no internet.
 * - On the home page, fills #offlineStatus with how many pages are saved.
 * Works only over https or localhost (not when opened as a file:// page).
 */
(function offline(){
  if (window.__offlineLoaded) return;
  window.__offlineLoaded = true;

  const script = document.currentScript;
  const ROOT = new URL("../", script ? script.src : location.href).href;   // site root
  const css = (el, s) => { el.style.cssText = s; return el; };

  /* ---------- manifest + icons (for install) ---------- */
  function addHead(tag, attrs) {
    const el = document.createElement(tag);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, v));
    document.head.appendChild(el);
  }
  if (!document.querySelector('link[rel="manifest"]')) {
    addHead("link", { rel: "manifest", href: ROOT + "manifest.webmanifest" });
    addHead("link", { rel: "apple-touch-icon", href: ROOT + "assets/apple-touch-icon.png" });
    addHead("link", { rel: "icon", type: "image/png", href: ROOT + "assets/icon-192.png" });
    addHead("meta", { name: "theme-color", content: "#2f6f4e" });
    addHead("meta", { name: "apple-mobile-web-app-capable", content: "yes" });
  }

  /* ---------- "Offline" pill ---------- */
  const pill = css(document.createElement("div"),
    "position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:9999;" +
    "padding:6px 14px;border-radius:999px;font:13px/1.4 system-ui,sans-serif;" +
    "background:var(--panel,#fff);color:var(--text,#1f2328);border:1px solid var(--line,#e6e6e3);" +
    "box-shadow:0 4px 16px rgba(0,0,0,.12);display:none;pointer-events:none;");
  let pillTimer = null;
  function showPill(text, ms) {
    if (!document.body) return;
    if (!pill.isConnected) document.body.appendChild(pill);
    pill.textContent = text;
    pill.style.display = "block";
    clearTimeout(pillTimer);
    if (ms) pillTimer = setTimeout(() => { pill.style.display = "none"; }, ms);
  }
  function onlineState() {
    if (navigator.onLine) { if (pill.textContent.startsWith("Offline")) pill.style.display = "none"; }
    else showPill("Offline · showing your saved copy");
  }
  window.addEventListener("online", onlineState);
  window.addEventListener("offline", onlineState);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", onlineState);
  else onlineState();

  if (!("serviceWorker" in navigator) || location.protocol === "file:") return;

  /* ---------- home page status line ---------- */
  const ago = t => {
    const m = Math.round((Date.now() - t) / 60000);
    if (m < 1) return "just now";
    if (m < 60) return m + " min ago";
    const h = Math.round(m / 60);
    return h < 24 ? h + " h ago" : Math.round(h / 24) + " d ago";
  };
  function renderStatus(msg) {
    const el = document.getElementById("offlineStatus");
    if (!el) return;
    el.hidden = false;
    let text;
    if (msg.type === "offline-progress") text = `Saving notes for offline… ${msg.pages} pages`;
    else if (msg.crawling) text = `Saving notes for offline… ${msg.pages} pages so far`;
    else if (msg.pages) text = `✓ Available offline · ${msg.pages} pages saved` + (msg.at ? ` · updated ${ago(msg.at)}` : "");
    else text = "Saving notes for offline…";
    el.innerHTML = "";
    el.append(text);
    if (msg.type !== "offline-progress" && !msg.crawling && navigator.onLine) {
      const btn = document.createElement("button");
      btn.className = "ghost";
      btn.textContent = "Update now";
      css(btn, "margin-left:10px;padding:2px 10px;font-size:12px;");
      btn.onclick = () => {
        renderStatus({ type: "offline-progress", pages: 0 });
        navigator.serviceWorker.controller &&
          navigator.serviceWorker.controller.postMessage({ type: "sync", force: true });
      };
      el.appendChild(btn);
    }
  }

  /* ---------- messages from the service worker ---------- */
  let firstSave = false;
  try { firstSave = !localStorage.getItem("offline-saved"); } catch (e) {}

  navigator.serviceWorker.addEventListener("message", e => {
    const msg = e.data || {};
    if (msg.type === "offline-progress") renderStatus(msg);
    if (msg.type === "offline-ready" || msg.type === "offline-status") {
      if (msg.type === "offline-ready") {
        // ask again so the count includes everything in the cache
        navigator.serviceWorker.controller &&
          navigator.serviceWorker.controller.postMessage({ type: "status" });
        if (firstSave && msg.pages > 0) {
          firstSave = false;
          try { localStorage.setItem("offline-saved", "1"); } catch (err) {}
          showPill(`✓ ${msg.pages} pages saved — notes now work offline`, 5000);
        }
        return;
      }
      renderStatus(msg);
    }
  });

  /* ---------- register ---------- */
  window.addEventListener("load", () => {
    navigator.serviceWorker.register(ROOT + "sw.js", { scope: ROOT })
      .then(() => navigator.serviceWorker.ready)
      .then(reg => {
        const sw = navigator.serviceWorker.controller || reg.active;
        if (!sw) return;
        sw.postMessage({ type: "sync" });     // re-crawls only if the last one is >12 h old
        sw.postMessage({ type: "status" });
      })
      .catch(() => {});
  });
})();
