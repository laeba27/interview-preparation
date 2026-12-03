/* ===== Time manager: shared data + helpers for planner.html and time-log.html =====
   Everything lives in one localStorage key so both pages see the same tasks, tags and log. */
const TM = (function () {
  const KEY = "time-manager-v1";
  const pad = n => String(n).padStart(2, "0");
  const key = d => d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  const parse = k => { const p = k.split("-").map(Number); return new Date(p[0], p[1] - 1, p[2]); };
  const today = () => key(new Date());
  const addDays = (k, n) => { const d = parse(k); d.setDate(d.getDate() + n); return key(d); };
  const weekday = k => parse(k).getDay();
  const nowMin = () => { const d = new Date(); return d.getHours() * 60 + d.getMinutes(); };
  const fmtDate = (k, o) => parse(k).toLocaleDateString("en-IN",
    o || { weekday: "short", day: "numeric", month: "short" });
  const toMin = s => { const p = s.split(":").map(Number); return p[0] * 60 + p[1]; };
  const hhmm = m => pad(Math.floor(m / 60) % 24) + ":" + pad(m % 60);
  // 12-hour clock for display: 450 -> "7:30 am", 1440 -> "12:00 am"
  const clock = m => { const h = Math.floor(m / 60) % 24, h12 = h % 12 || 12;
    return h12 + ":" + pad(m % 60) + (h < 12 ? " am" : " pm"); };
  const dur = m => { m = Math.round(m); const h = Math.floor(m / 60), r = m % 60;
    return h ? (r ? h + "h " + r + "m" : h + "h") : r + "m"; };
  const esc = s => String(s).replace(/[&<>"']/g, c =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  let seq = 0;
  const uid = () => Date.now().toString(36) + (seq++).toString(36) + Math.random().toString(36).slice(2, 5);

  function defaults() {
    const t = today(), all = [0, 1, 2, 3, 4, 5, 6], monSat = [1, 2, 3, 4, 5, 6];
    const r = (title, time, days) => ({ id: uid(), title, time, days: days || all.slice(), created: t, archived: null });
    const tg = (name, color) => ({ id: uid(), name, color });
    return {
      routine: [
        r("Wake up", "07:00"), r("Workout / yoga 40 min", "07:30", monSat),
        r("DSA practice 1 hr", "10:00"), r("Revise notes 1 hr", "12:00"),
        r("Evening walk 30 min", "18:30"), r("Drink 2.5 L water", ""), r("Sleep by 11 pm", "23:00")
      ],
      days: {},
      tags: [
        tg("Study", "g"), tg("Coding / DSA", "g"), tg("Interview prep", "g"), tg("Gym / Workout", "g"),
        tg("Reading", "g"), tg("Work", "g"), tg("Walk", "g"),
        tg("Sleep", "y"), tg("Eating", "y"), tg("Getting ready", "y"), tg("Chores", "y"),
        tg("Commute", "y"), tg("Family time", "y"), tg("Break", "y"),
        tg("Social media", "r"), tg("Movie / Series", "r"), tg("YouTube", "r"), tg("Gaming", "r"),
        tg("Scrolling / Idle", "r")
      ],
      log: {},
      running: null
    };
  }
  function normalize(s) {
    s.routine = Array.isArray(s.routine) ? s.routine : [];
    s.tags = Array.isArray(s.tags) ? s.tags : [];
    s.days = s.days && typeof s.days === "object" ? s.days : {};
    s.log = s.log && typeof s.log === "object" ? s.log : {};
    s.running = s.running || null;
    return s;
  }
  function load() {
    let s = null;
    try { s = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
    if (!s || !Array.isArray(s.routine)) { s = defaults(); write(s); }
    return normalize(s);
  }
  function write(s) {
    try { localStorage.setItem(KEY, JSON.stringify(s)); }
    catch (e) { alert("Could not save — browser storage is full or blocked."); }
  }

  const api = {
    pad, key, parse, today, addDays, weekday, nowMin, fmtDate, toMin, hhmm, clock, dur, esc, uid,
    state: load(),
    onChange: null,
    save: () => write(api.state)
  };

  /* ---------- tasks ---------- */
  api.day = (k, create) => {
    let d = api.state.days[k];
    if (!d && create) d = api.state.days[k] = { done: {}, extras: [] };
    if (d) { d.done = d.done || {}; d.extras = d.extras || []; }
    return d;
  };
  api.scheduled = (r, k) => r.created <= k && (!r.archived || k < r.archived) && r.days.indexOf(weekday(k)) >= 0;
  const byTime = (a, b) => (a.time || "99") < (b.time || "99") ? -1 : (a.time || "99") > (b.time || "99") ? 1 : 0;
  api.tasksFor = k => {
    const d = api.state.days[k] || { done: {}, extras: [] };
    const routine = api.state.routine.filter(r => api.scheduled(r, k))
      .map(r => ({ kind: "r", id: r.id, title: r.title, time: r.time, done: !!(d.done || {})[r.id] }))
      .sort(byTime);
    const extras = (d.extras || []).map(x => ({ kind: "x", id: x.id, title: x.title, time: x.time || "", done: !!x.done }));
    return { routine, extras };
  };
  api.toggle = (k, kind, id) => {
    const d = api.day(k, true);
    if (kind === "r") { if (d.done[id]) delete d.done[id]; else d.done[id] = 1; }
    else { const x = d.extras.find(x => x.id === id); if (x) x.done = !x.done; }
    api.save();
  };
  api.taskStats = k => {
    const t = api.tasksFor(k), all = t.routine.concat(t.extras);
    const done = all.filter(x => x.done).length;
    return { done, total: all.length, pct: all.length ? done / all.length : 0 };
  };

  /* ---------- time log ---------- */
  api.entries = k => (api.state.log[k] || []).slice().sort((a, b) => a.s - b.s || a.e - b.e);
  api.tag = id => api.state.tags.find(t => t.id === id) || { id, name: "Untagged", color: "n" };
  api.visibleTags = () => {
    const order = { g: 0, y: 1, r: 2 };
    return api.state.tags.filter(t => !t.hidden).sort((a, b) => order[a.color] - order[b.color]);
  };
  // the part of the day that can be logged so far: whole day in the past, up to now today, nothing ahead
  api.span = k => { const t = today(); return k < t ? 1440 : k === t ? nowMin() : 0; };
  api.logStats = k => {
    const st = { g: 0, y: 0, r: 0, n: 0, byTag: {}, covered: 0 };
    const es = api.entries(k), span = api.span(k);
    es.forEach(e => {
      const m = e.e - e.s, c = api.tag(e.tag).color;
      st[c] += m; st.byTag[e.tag] = (st.byTag[e.tag] || 0) + m;
    });
    let reach = 0;  // union of entries clipped to the span, so overlaps aren't counted twice
    es.forEach(e => { const s = Math.max(e.s, reach), en = Math.min(e.e, span);
      if (en > s) st.covered += en - s; reach = Math.max(reach, e.e); });
    st.logged = st.g + st.y + st.r + st.n;
    st.unlogged = Math.max(0, span - st.covered);
    return st;
  };
  function push(k, s, e, tag, text) {
    (api.state.log[k] = api.state.log[k] || []).push({ id: uid(), s, e, tag, text });
  }
  // end <= start means the entry runs past midnight: split it across the two days
  api.addEntry = (k, s, e, tag, text) => {
    if (e > s) push(k, s, e, tag, text);
    else { push(k, s, 1440, tag, text); if (e > 0) push(addDays(k, 1), 0, e, tag, text); }
  };
  api.addSpan = (fromMs, toMs, tag, text) => {
    let cur = new Date(fromMs);
    cur.setSeconds(0, 0);
    while (cur.getTime() < toMs) {
      const k = key(cur), s = cur.getHours() * 60 + cur.getMinutes();
      const next = parse(addDays(k, 1));
      if (toMs <= next.getTime()) {
        const end = new Date(toMs), e = end.getHours() * 60 + end.getMinutes();
        if (e > s) push(k, s, e, tag, text);
        break;
      }
      push(k, s, 1440, tag, text);
      cur = next;
    }
  };
  api.removeEntry = (k, id) => {
    const l = api.state.log[k] || [];
    const i = l.findIndex(e => e.id === id);
    if (i >= 0) l.splice(i, 1);
    if (!l.length) delete api.state.log[k];
  };

  /* ---------- GitHub-style heatmap ----------
     opt.level(k) -> [0..4, tooltip]; opt.onPick(k); opt.sel; opt.red for the red scale */
  api.heatmap = (box, opt) => {
    const t = today(), end = addDays(t, 6 - weekday(t)), start = addDays(end, -53 * 7 + 1);
    const prevWrap = box.querySelector(".hm-wrap"), prevScroll = prevWrap ? prevWrap.scrollLeft : null;
    let cells = "", months = "", lastMonth = -1, lastCol = -9, k = start;
    for (let i = 0; i < 53 * 7; i++, k = addDays(k, 1)) {
      if (i % 7 === 0) {
        const col = i / 7, m = parse(k).getMonth();
        if (m !== lastMonth) {
          if (col - lastCol >= 3) months += '<span style="grid-column:' + (col + 1) + '">' +
            parse(k).toLocaleDateString("en-IN", { month: "short" }) + "</span>";
          lastMonth = m; lastCol = col;
        }
      }
      if (k > t) { cells += '<i class="x"></i>'; continue; }
      const lv = opt.level(k);
      cells += '<i class="l' + lv[0] + (k === opt.sel ? " sel" : k === t ? " now" : "") +
        '" data-k="' + k + '" title="' + esc(lv[1]) + '"></i>';
    }
    const legend = [0, 1, 2, 3, 4].map(n => '<i class="l' + n + '"></i>').join("");
    box.innerHTML =
      '<div class="hm-wrap' + (opt.red ? " red" : "") + '"><div class="hm-grid"><span></span>' +
      '<div class="hm-months">' + months + "</div>" +
      '<div class="hm-days"><span></span><span>Mon</span><span></span><span>Wed</span><span></span><span>Fri</span><span></span></div>' +
      '<div class="hm">' + cells + "</div></div></div>" +
      '<div class="hm-foot"><span class="hm-info">' + esc(opt.info || "Hover or tap a square to see that day.") + "</span>" +
      '<span class="legend' + (opt.red ? " red" : "") + '"><span>Less</span>' + legend + "<span>More</span></span></div>";
    const wrap = box.querySelector(".hm-wrap"), info = box.querySelector(".hm-info");
    wrap.scrollLeft = prevScroll == null ? wrap.scrollWidth : prevScroll;
    box.querySelector(".hm").addEventListener("mouseover", e => {
      if (e.target.dataset.k) info.textContent = e.target.title;
    });
    box.querySelector(".hm").addEventListener("click", e => {
      if (e.target.dataset.k) opt.onPick(e.target.dataset.k);
    });
  };

  /* ---------- date bar: ‹ [date] › Today + heading ---------- */
  api.dateBar = (get, set) => {
    const inp = document.getElementById("dateIn");
    document.getElementById("prev").onclick = () => set(addDays(get(), -1));
    document.getElementById("next").onclick = () => set(addDays(get(), 1));
    document.getElementById("todayBtn").onclick = () => set(today());
    inp.onchange = () => { if (inp.value) set(inp.value); };
    return k => {
      inp.value = k;
      const diff = Math.round((parse(k) - parse(today())) / 864e5);
      const rel = diff === 0 ? "Today" : diff === -1 ? "Yesterday" : diff === 1 ? "Tomorrow" :
        diff < 0 ? -diff + " days ago" : "in " + diff + " days";
      document.getElementById("dateTitle").innerHTML =
        esc(fmtDate(k, { weekday: "long", day: "numeric", month: "long", year: "numeric" })) +
        '<span class="rel">' + rel + "</span>";
    };
  };
  api.hashDate = () => /^#\d{4}-\d{2}-\d{2}$/.test(location.hash) ? location.hash.slice(1) : today();

  /* ---------- theme, backup, other tabs ---------- */
  (function theme() {
    const btn = document.getElementById("theme");
    if (!btn) return;
    const label = () => btn.textContent =
      document.documentElement.getAttribute("data-theme") === "dark" ? "Light mode" : "Dark mode";
    label();
    btn.onclick = () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem("notes-theme", next); } catch (e) {}
      label();
    };
  })();
  (function backup() {
    const ex = document.getElementById("exportBtn"), im = document.getElementById("importBtn"),
      file = document.getElementById("importFile");
    if (!ex) return;
    ex.onclick = () => {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([JSON.stringify(api.state, null, 1)], { type: "application/json" }));
      a.download = "time-manager-backup-" + today() + ".json";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    };
    im.onclick = () => file.click();
    file.onchange = () => {
      const f = file.files[0];
      file.value = "";
      if (!f) return;
      f.text().then(txt => {
        const s = JSON.parse(txt);
        if (!s || !Array.isArray(s.routine) || !Array.isArray(s.tags)) throw new Error("bad");
        if (!confirm("Replace all tasks, tags and time log here with this backup?")) return;
        api.state = normalize(s); api.save();
        if (api.onChange) api.onChange();
      }).catch(() => alert("That file is not a time-manager backup."));
    };
  })();
  window.addEventListener("storage", e => {
    if (e.key === KEY) { api.state = load(); if (api.onChange) api.onChange(); }
  });

  return api;
})();

/* Offline support: load offline.js from the same folder as this file. */
(function loadOffline(){
  var me = document.currentScript;
  if (!me || window.__offlineLoaded) return;
  var s = document.createElement("script");
  s.src = new URL("offline.js", me.src).href;
  document.body.appendChild(s);
})();
