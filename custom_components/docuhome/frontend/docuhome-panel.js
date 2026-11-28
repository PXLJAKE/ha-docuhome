// DocuHome sidebar panel. Plain web component, no build step, no libraries.
// The document comes from Home Assistant over the authenticated websocket
// (admins only), so nothing is ever served as a public file.

const TEXT = {
  de: {
    rebuild: "Jetzt neu erstellen",
    building: "Wird erstellt…",
    html: "HTML",
    markdown: "Markdown",
    search: "In der Doku suchen…",
    generated: "Erstellt",
    why: "Warum",
    files: "Dateien",
    notReady: "Die Doku wird gerade das erste Mal erstellt. Das dauert nur einen Moment.",
    error: "Fehler",
    took: "Dauer",
    saved: "gespeichert in",
    unchanged: "unverändert, nichts neu geschrieben",
  },
  en: {
    rebuild: "Rebuild now",
    building: "Building…",
    html: "HTML",
    markdown: "Markdown",
    search: "Search the documentation…",
    generated: "Built",
    why: "Why",
    files: "Files",
    notReady: "The documentation is being built for the first time. This only takes a moment.",
    error: "Error",
    took: "Took",
    saved: "saved in",
    unchanged: "unchanged, nothing rewritten",
  },
};

const STYLE = `
:host{display:block;min-height:100vh;background:var(--primary-background-color);color:var(--primary-text-color);
  --card:var(--card-background-color,#fff);--line:var(--divider-color,#e3e6ea);--muted:var(--secondary-text-color,#5f6670);
  --soft:var(--secondary-background-color,rgba(127,127,127,.1));--accent:var(--primary-color,#2563eb);
  font-family:var(--paper-font-body1_-_font-family,system-ui,sans-serif)}
.top{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:8px;height:56px;padding:0 12px;
  background:var(--app-header-background-color,var(--primary-color));color:var(--app-header-text-color,#fff)}
.top h1{flex:1;margin:0;font-size:20px;font-weight:400;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.top button{border:0;border-radius:18px;padding:8px 14px;font:inherit;font-size:14px;cursor:pointer;
  background:rgba(255,255,255,.18);color:inherit}
.top button:hover{background:rgba(255,255,255,.28)}.top button[disabled]{opacity:.6;cursor:default}
.wrap{max-width:1200px;margin:0 auto;padding:16px}
.meta{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}
.meta span{font-size:13px;color:var(--muted);padding:3px 10px;border-radius:999px;background:var(--card);
  border:1px solid var(--line)}
.tools{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
.tools input{flex:1 1 240px;padding:11px 14px;border-radius:12px;border:1px solid var(--line);background:var(--card);
  color:var(--primary-text-color);font:inherit}
.tools input:focus{outline:2px solid var(--accent);outline-offset:-1px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}
.chips a{padding:6px 12px;border-radius:16px;background:var(--card);border:1px solid var(--line);
  color:var(--primary-text-color);text-decoration:none;font-size:14px}
.chips a:hover{border-color:var(--primary-color)}
.err{background:rgba(255,152,0,.16);padding:10px 14px;border-radius:10px;margin-bottom:12px}
.empty{padding:40px 16px;text-align:center;color:var(--muted)}
`;

class DocuHomePanel extends HTMLElement {
  constructor() {
    super();
    this._data = null;
    this._loading = false;
    this.attachShadow({ mode: "open" });
  }

  set hass(hass) {
    const first = !this._hass;
    this._hass = hass;
    if (this._menu) this._menu.hass = hass;
    if (first) this._load();
  }

  set narrow(narrow) {
    this._narrow = narrow;
    if (this._menu) this._menu.narrow = narrow;
  }

  get _t() {
    const lang = (this._data && this._data.language) || (this._hass && this._hass.language) || "en";
    return TEXT[lang.startsWith("de") ? "de" : "en"];
  }

  async _load() {
    try {
      this._data = await this._hass.callWS({ type: "docuhome/document" });
      this._error = null;
    } catch (err) {
      this._error = err.message || String(err);
    }
    this._render();
    if (this._data && !this._data.ready) setTimeout(() => this._load(), 4000);
  }

  async _rebuild() {
    this._loading = true;
    this._render();
    try {
      this._data = await this._hass.callWS({ type: "docuhome/generate" });
      this._error = null;
    } catch (err) {
      this._error = err.message || String(err);
    }
    this._loading = false;
    this._render();
  }

  async _download(format) {
    try {
      const res = await this._hass.callWS({ type: "docuhome/download", format });
      const type = format === "html" ? "text/html" : "text/markdown";
      const url = URL.createObjectURL(new Blob([res.content], { type: `${type};charset=utf-8` }));
      const a = document.createElement("a");
      a.href = url;
      a.download = res.filename;
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    } catch (err) {
      this._error = err.message || String(err);
      this._render();
    }
  }

  _filter(query) {
    const q = query.trim().toLowerCase();
    const root = this.shadowRoot;
    root.querySelectorAll(".dh-table tbody tr, .dh-list li, .dh-card").forEach((el) => {
      el.classList.toggle("dh-hidden", !!q && !el.textContent.toLowerCase().includes(q));
    });
    // Hide whole chapters that have nothing left to show.
    root.querySelectorAll(".dh-section").forEach((sec) => {
      const items = sec.querySelectorAll(".dh-table tbody tr, .dh-list li, .dh-card");
      const visible = sec.querySelectorAll(
        ".dh-table tbody tr:not(.dh-hidden), .dh-list li:not(.dh-hidden), .dh-card:not(.dh-hidden)"
      );
      sec.classList.toggle("dh-hidden", !!q && items.length > 0 && visible.length === 0);
    });
  }

  _render() {
    const t = this._t;
    const d = this._data;
    const root = this.shadowRoot;
    root.innerHTML = "";

    const style = document.createElement("style");
    style.textContent = STYLE + ((d && d.css) || "");
    root.appendChild(style);

    const top = document.createElement("div");
    top.className = "top";
    this._menu = document.createElement("ha-menu-button");
    this._menu.hass = this._hass;
    this._menu.narrow = this._narrow;
    top.appendChild(this._menu);
    const h1 = document.createElement("h1");
    h1.textContent = (d && d.title) || "DocuHome";
    top.appendChild(h1);
    const mk = (label, fn, disabled) => {
      const b = document.createElement("button");
      b.textContent = label;
      b.disabled = !!disabled;
      b.addEventListener("click", fn);
      top.appendChild(b);
    };
    mk(this._loading ? t.building : t.rebuild, () => this._rebuild(), this._loading);
    if (d && d.ready) {
      mk(t.html, () => this._download("html"));
      mk(t.markdown, () => this._download("markdown"));
    }
    root.appendChild(top);

    const wrap = document.createElement("div");
    wrap.className = "wrap";
    root.appendChild(wrap);

    if (this._error) {
      const e = document.createElement("div");
      e.className = "err";
      e.textContent = `${t.error}: ${this._error}`;
      wrap.appendChild(e);
    }
    if (!d || !d.ready) {
      const e = document.createElement("div");
      e.className = "empty";
      e.textContent = t.notReady;
      wrap.appendChild(e);
      return;
    }

    const meta = document.createElement("div");
    meta.className = "meta";
    const when = new Date(d.generated).toLocaleString(this._hass.locale?.language || undefined, {
      dateStyle: "medium",
      timeStyle: "short",
    });
    const pills = [`${t.generated}: ${when}`, `${t.why}: ${d.reason}`, `${t.took}: ${d.duration_ms} ms`];
    if (d.output_dir) {
      pills.push(
        d.files_written
          ? `${t.files}: ${d.files_written} ${t.saved} ${d.output_dir}`
          : `${t.files}: ${t.unchanged}`
      );
    }
    pills.forEach((text) => {
      const span = document.createElement("span");
      span.textContent = text;
      meta.appendChild(span);
    });
    wrap.appendChild(meta);
    (d.errors || []).forEach((msg) => {
      const e = document.createElement("div");
      e.className = "err";
      e.textContent = msg;
      wrap.appendChild(e);
    });

    const tools = document.createElement("div");
    tools.className = "tools";
    const input = document.createElement("input");
    input.type = "search";
    input.placeholder = t.search;
    input.addEventListener("input", (ev) => this._filter(ev.target.value));
    tools.appendChild(input);
    wrap.appendChild(tools);

    const chips = document.createElement("div");
    chips.className = "chips";
    d.sections.forEach((s) => {
      const a = document.createElement("a");
      a.href = `#${s.key}`;
      a.textContent = s.title;
      a.addEventListener("click", (ev) => {
        ev.preventDefault();
        const target = root.getElementById(s.key);
        if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      chips.appendChild(a);
    });
    wrap.appendChild(chips);

    // The HTML is built by DocuHome on the server from escaped text only.
    const doc = document.createElement("div");
    doc.className = "doc";
    doc.innerHTML = d.html;
    doc.querySelectorAll('a.dh-stat[href^="#"]').forEach((a) => {
      a.addEventListener("click", (ev) => {
        ev.preventDefault();
        const target = root.getElementById(a.getAttribute("href").slice(1));
        if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
    wrap.appendChild(doc);
  }
}

if (!customElements.get("docuhome-panel")) {
  customElements.define("docuhome-panel", DocuHomePanel);
}
