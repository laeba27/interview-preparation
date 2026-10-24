/* ===== Copy / Edit buttons on code blocks =====
   Every <pre><code> in <main> gets a small toolbar:
     Copy  — copies the code (edited version if you changed it)
     Edit  — type straight into the block; Tab indents, Esc or Done finishes
     Reset — shown once edited; brings back the original
   Edits are saved in this browser per page and per block. If the original
   code on the page changes later, the old edit is dropped automatically. */
(function codeTools(){
  const blocks = [...document.querySelectorAll("main pre > code")];
  if (!blocks.length) return;

  const PAGE = location.pathname.replace(/\.html$/, "").split("/").filter(Boolean).slice(-2).join("/");
  const ls = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} },
    del(k) { try { localStorage.removeItem(k); } catch (e) {} },
  };
  // Short fingerprint of the original code, so stale edits are ignored
  const hash = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h.toString(36); };

  const editable = (() => {                    // plain-text editing where supported
    const d = document.createElement("div");
    d.contentEditable = "plaintext-only";
    return d.contentEditable === "plaintext-only" ? "plaintext-only" : "true";
  })();

  async function copyText(text) {
    try { await navigator.clipboard.writeText(text); return true; }
    catch (e) {                                // file:// or older browsers
      const ta = document.createElement("textarea");
      ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      let ok = false; try { ok = document.execCommand("copy"); } catch (e2) {}
      ta.remove(); return ok;
    }
  }

  const button = (label, cls) => {
    const b = document.createElement("button");
    b.type = "button"; b.className = `code-btn ${cls}`; b.textContent = label;
    return b;
  };

  blocks.forEach((code, i) => {
    const pre = code.parentElement;
    const original = code.textContent;
    const key = `code-edit:${PAGE}:${i}:${hash(original)}`;

    const bar = document.createElement("div");
    bar.className = "code-tools";
    const copyBtn = button("Copy", "code-copy");
    const editBtn = button("Edit", "code-edit");
    const resetBtn = button("Reset", "code-reset");
    bar.append(copyBtn, editBtn, resetBtn);
    pre.classList.add("has-tools");
    pre.prepend(bar);

    // While editing, innerText keeps line breaks the browser stores as <br>/<div>
    // (innerText only works while the block is visible; otherwise use textContent)
    const current = () => pre.classList.contains("code-editing") && code.getClientRects().length
      ? code.innerText.replace(/\n$/, "") : code.textContent;
    const markEdited = () => {
      const changed = current() !== original;
      pre.classList.toggle("code-edited", changed);
      resetBtn.hidden = !changed;
    };

    const saved = ls.get(key);
    if (saved !== null && saved !== original) code.textContent = saved;
    markEdited();

    copyBtn.addEventListener("click", async () => {
      const ok = await copyText(current());
      copyBtn.textContent = ok ? "Copied ✓" : "Press ⌘/Ctrl+C";
      setTimeout(() => (copyBtn.textContent = "Copy"), 1600);
    });

    const save = () => {
      const text = current();
      text === original ? ls.del(key) : ls.set(key, text);
      markEdited();
    };

    function startEdit() {
      code.contentEditable = editable;
      code.spellcheck = false;
      pre.classList.add("code-editing");
      editBtn.textContent = "Done";
      code.focus();
    }
    function stopEdit() {
      const text = current();
      code.removeAttribute("contenteditable");
      pre.classList.remove("code-editing");
      editBtn.textContent = "Edit";
      code.textContent = text;                 // drop any stray formatting the browser added
      save();
    }

    editBtn.addEventListener("click", () => pre.classList.contains("code-editing") ? stopEdit() : startEdit());
    resetBtn.addEventListener("click", () => {
      if (!confirm("Discard your edits and restore the original code?")) return;
      if (pre.classList.contains("code-editing")) stopEdit();
      code.textContent = original;
      save();
    });

    code.addEventListener("input", save);
    code.addEventListener("keydown", e => {
      if (!pre.classList.contains("code-editing")) return;
      if (e.key === "Escape") { e.preventDefault(); stopEdit(); editBtn.focus(); }
      if (e.key === "Tab" && !e.shiftKey) { e.preventDefault(); document.execCommand("insertText", false, "    "); }
    });
  });
})();
