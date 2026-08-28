(() => {
  const NAV = [
    { id: "dashboard", label: "Dashboard", eye: "Command center" },
    { id: "studio", label: "Audio Studio", eye: "Voice atelier" },
    { id: "queue", label: "Queue", eye: "Production board" },
    { id: "uploads", label: "Publishing", eye: "Release desk" },
    { id: "ai", label: "AI Lab", eye: "Copy & scripts" },
    { id: "analytics", label: "Analytics", eye: "House performance" },
    { id: "settings", label: "Settings", eye: "Maison preferences" },
    { id: "logs", label: "Logs", eye: "Atelier journal" },
  ];

  const ICONS = {
    dashboard: "M4 13h6V4H4v9zm0 7h6v-5H4v5zm8 0h8V11h-8v9zm0-18v6h8V2h-8z",
    studio: "M12 3a4 4 0 00-4 4v6a4 4 0 108 0V7a4 4 0 00-4-4zm-7 9a7 7 0 0014 0h2a9 9 0 01-18 0h2z",
    queue: "M4 6h16v2H4V6zm0 5h16v2H4v-2zm0 5h10v2H4v-2z",
    uploads: "M5 20h14v-2H5v2zM12 2l5 5h-3v6h-4V7H7l5-5z",
    ai: "M12 2l2.4 6.6L21 11l-6.6 2.4L12 20l-2.4-6.6L3 11l6.6-2.4L12 2z",
    analytics: "M4 20h16v-2H4v2zm2-4h3V8H6v8zm5 0h3V4h-3v12zm5 0h3v-7h-3v7z",
    settings: "M19.14 12.94a7.5 7.5 0 000-1.88l2.03-1.58-1.92-3.32-2.39.96a7.4 7.4 0 00-1.63-.94L14.5 2h-5l-.73 3.18c-.58.22-1.12.53-1.63.94l-2.39-.96L2.83 8.48l2.03 1.58a7.5 7.5 0 000 1.88L2.83 15.52l1.92 3.32 2.39-.96c.5.41 1.05.72 1.63.94L9.5 22h5l.73-3.18c.58-.22 1.12-.53 1.63-.94l2.39.96 1.92-3.32-2.03-1.58zM12 15.5A3.5 3.5 0 1112 8.5a3.5 3.5 0 010 7z",
    logs: "M5 4h14v2H5V4zm0 4h14v12H5V8zm2 2v8h10v-8H7z",
  };

  const state = {
    page: "dashboard",
    queue: [],
    voices: [],
    studio: {
      topic: "",
      audience: "",
      tone: "Cinematic",
      duration: "60s",
      script: "",
      voice_id: "en-US-AriaNeural",
      rate: 0,
      pitch: 0,
      job: null,
    },
    filter: "all",
    search: "",
  };

  const view = () => document.getElementById("view");

  async function api(path, options = {}) {
    const opts = { headers: {}, ...options };
    if (opts.body && !(opts.body instanceof FormData) && typeof opts.body !== "string") {
      opts.headers["Content-Type"] = "application/json";
      opts.body = JSON.stringify(opts.body);
    }
    const res = await fetch(path, opts);
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const detail = data.detail || data.message || res.statusText;
      throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
    }
    return data;
  }

  function toast(message, kind = "ok") {
    const host = document.getElementById("toasts");
    const el = document.createElement("div");
    el.className = "toast";
    el.innerHTML = `<strong>${kind === "ok" ? "LuxeFlow" : "Notice"}</strong><div>${esc(message)}</div>`;
    host.appendChild(el);
    setTimeout(() => el.remove(), 4200);
  }

  function esc(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function badge(status) {
    const key = String(status || "Waiting").toLowerCase();
    return `<span class="badge ${esc(key)}">${esc(status || "Waiting")}</span>`;
  }

  function svg(id) {
    return `<svg viewBox="0 0 24 24" fill="currentColor"><path d="${ICONS[id] || ICONS.dashboard}"></path></svg>`;
  }

  function navigate(id) {
    state.page = id;
    location.hash = `#/${id}`;
    document.querySelectorAll(".nav button").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.page === id);
    });
    const meta = NAV.find((item) => item.id === id) || NAV[0];
    document.getElementById("top-title").textContent = meta.label;
    document.getElementById("top-eyebrow").textContent = meta.eye;
    render();
  }

  function renderNav() {
    document.getElementById("nav").innerHTML = NAV.map(
      (item) =>
        `<button data-page="${item.id}" class="${item.id === state.page ? "active" : ""}">${svg(item.id)}<span>${item.label}</span></button>`
    ).join("");
    document.getElementById("nav").onclick = (event) => {
      const btn = event.target.closest("button");
      if (btn) navigate(btn.dataset.page);
    };
  }

  async function render() {
    const page = state.page;
    view().innerHTML = `<div class="card"><p class="empty">Composing the ${esc(page)}…</p></div>`;
    try {
      if (page === "dashboard") await renderDashboard();
      else if (page === "studio") await renderStudio();
      else if (page === "queue") await renderQueue();
      else if (page === "uploads") await renderUploads();
      else if (page === "ai") await renderAI();
      else if (page === "analytics") await renderAnalytics();
      else if (page === "settings") await renderSettings();
      else if (page === "logs") await renderLogs();
    } catch (err) {
      view().innerHTML = `<div class="card"><p class="empty">${esc(err.message)}</p></div>`;
    }
  }

  async function renderDashboard() {
    const data = await api("/api/dashboard");
    const s = data.stats || {};
    const cards = [
      ["In atelier", s.total_videos, `${s.created_today || 0} captured today`],
      ["Waiting", s.waiting, "Ready for the desk"],
      ["Published", s.uploaded, `${s.success_rate || 0}% success`],
      ["Failed", s.failed, "Need a second pass"],
      ["Audio cuts", s.audio_clips, "Neural voiceovers"],
      ["Video cuts", s.video_clips, "Picture masters"],
      ["Storage", `${s.storage_mb || 0} MB`, "House archive"],
      ["Live jobs", (s.uploading || 0) + (s.preparing || 0), "Currently in motion"],
    ];
    const activity = (data.activity || [])
      .map(
        (row) =>
          `<tr><td>${esc(row.kind)}</td><td>${esc(row.message)}</td><td>${esc(row.created_at || "")}</td></tr>`
      )
      .join("") || `<tr><td colspan="3" class="empty">The journal is still quiet.</td></tr>`;
    const recent = (data.recent || [])
      .map(
        (row) =>
          `<tr><td>${esc(row.title || row.filename)}</td><td>${badge(row.status)}</td><td>${esc(row.duration || "—")}</td></tr>`
      )
      .join("") || `<tr><td colspan="3" class="empty">Nothing published yet.</td></tr>`;
    const st = data.status || {};
    view().innerHTML = `
      <section class="hero">
        <img src="/static/img/hero-studio.jpg" alt="" />
        <div class="veil"></div>
        <div class="hero-copy">
          <p class="eyebrow">${esc(data.greeting?.date || "")}</p>
          <h3>${esc(data.greeting?.hello || "Welcome")}, darling.</h3>
          <p>LuxeFlow is your private atelier for scripts, neural voice, queueing and publishing — one dark-gold pipeline from idea to air.</p>
          <div class="pipeline">
            <div class="step"><b>01 Script</b>AI copy that sounds expensive</div>
            <div class="step"><b>02 Voice</b>Neural narration, no studio booking</div>
            <div class="step"><b>03 Queue</b>Metadata, privacy, schedule</div>
            <div class="step"><b>04 Publish</b>YouTube or atelier demo</div>
          </div>
        </div>
      </section>
      <section class="grid stats">
        ${cards
          .map(
            ([label, value, sub]) =>
              `<article class="card stat"><div class="label">${esc(label)}</div><div class="value">${esc(value ?? 0)}</div><div class="sub">${esc(sub)}</div></article>`
          )
          .join("")}
      </section>
      <section class="grid two" style="margin-top:16px">
        <article class="card">
          <h3>Recent movement</h3>
          <div class="table-wrap"><table><thead><tr><th>Piece</th><th>Status</th><th>Length</th></tr></thead><tbody>${recent}</tbody></table></div>
        </article>
        <article class="card">
          <h3>House systems</h3>
          <div class="status-list">
            ${["database", "youtube", "ai", "tts"]
              .map((key) => {
                const item = st[key] || {};
                return `<div><span>${esc(key)}</span><strong>${item.ok ? "●" : "○"} ${esc(item.label || "")}</strong></div>`;
              })
              .join("")}
          </div>
          <div class="actions" style="margin-top:16px">
            <button class="btn" data-go="studio">Open studio</button>
            <button class="ghost" data-go="queue">Review queue</button>
          </div>
        </article>
      </section>
      <article class="card" style="margin-top:16px">
        <h3>Atelier journal</h3>
        <div class="table-wrap"><table><thead><tr><th>Kind</th><th>Note</th><th>When</th></tr></thead><tbody>${activity}</tbody></table></div>
      </article>
    `;
    view().querySelectorAll("[data-go]").forEach((btn) => {
      btn.onclick = () => navigate(btn.dataset.go);
    });
  }

  async function renderStudio() {
    if (!state.voices.length) {
      const pack = await api("/api/studio/voices");
      state.voices = pack.voices || [];
    }
    const jobs = (await api("/api/studio/jobs")).jobs || [];
    const s = state.studio;
    view().innerHTML = `
      <section class="grid studio">
        <article class="card composer">
          <h3>Write the room quiet.</h3>
          <p class="sub" style="color:var(--muted)">Generate a spoken script, choose a neural voice, and render an MP3 without leaving the maison.</p>
          <div class="field"><span>Topic</span><input id="st-topic" value="${esc(s.topic)}" placeholder="The quiet power of a well-cut voiceover" /></div>
          <div class="grid two">
            <div class="field"><span>Audience</span><input id="st-audience" value="${esc(s.audience)}" placeholder="Founders, editors, night-owls" /></div>
            <div class="field"><span>Tone</span>
              <select id="st-tone">${["Cinematic", "Professional", "Intimate", "Educational", "Bold"]
                .map((t) => `<option ${t === s.tone ? "selected" : ""}>${t}</option>`)
                .join("")}</select>
            </div>
          </div>
          <div class="field"><span>Length</span>
            <select id="st-duration">${["15s", "30s", "60s", "90s", "3min"]
              .map((t) => `<option ${t === s.duration ? "selected" : ""}>${t}</option>`)
              .join("")}</select>
          </div>
          <div class="actions">
            <button class="btn" id="st-script">Compose script</button>
            <button class="ghost" id="st-meta">Also write YouTube metadata</button>
          </div>
          <div class="field"><span>Spoken script</span><textarea id="st-script-text" class="script-box" placeholder="The first sentence should feel like a gloved hand on a brass door…">${esc(s.script)}</textarea></div>
        </article>
        <article class="card composer">
          <h4>Cast & render</h4>
          <div class="voice-grid" id="voice-grid">
            ${state.voices
              .map(
                (v) => `
                <div class="voice ${v.id === s.voice_id ? "active" : ""}" data-voice="${esc(v.id)}">
                  <b>${esc(v.name[0])}</b>
                  <div><b>${esc(v.name)}</b><small>${esc(v.style)} · ${esc(v.locale)}</small></div>
                  <small>${esc(v.gender)}</small>
                </div>`
              )
              .join("")}
          </div>
          <div class="field"><span>Pace ${s.rate}%</span><input id="st-rate" type="range" min="-20" max="20" value="${s.rate}" /></div>
          <div class="field"><span>Pitch ${s.pitch}Hz</span><input id="st-pitch" type="range" min="-20" max="20" value="${s.pitch}" /></div>
          <button class="btn" id="st-render">Render voiceover</button>
          <div class="player">
            <div class="wave ${s.job ? "" : "idle"}"></div>
            ${
              s.job
                ? `<audio controls src="${esc(s.job.media_url)}"></audio>
                   <div class="actions">
                     <a class="btn" href="${esc(s.job.media_url)}" download>Download MP3</a>
                     <button class="ghost" id="st-queue">Add to queue</button>
                   </div>
                   <p class="sub">${esc(s.job.filename)} · ${esc(s.job.duration)} · ${s.job.provider === "analog" ? "Maison Analog booth" : "Neural voice"}</p>`
                : `<p class="empty">No render yet. The waveform waits.</p>`
            }
          </div>
        </article>
      </section>
      <article class="card" style="margin-top:16px">
        <h3>Recent renders</h3>
        <div class="table-wrap"><table>
          <thead><tr><th>Topic</th><th>Voice</th><th>Length</th><th></th></tr></thead>
          <tbody>
            ${
              jobs
                .map(
                  (job) => `<tr>
                    <td>${esc(job.topic)}</td>
                    <td>${esc(job.voice_id)}</td>
                    <td>${esc(job.duration)}</td>
                    <td>${job.media_url ? `<a href="${esc(job.media_url)}" target="_blank">Listen</a>` : "—"}</td>
                  </tr>`
                )
                .join("") || `<tr><td colspan="4" class="empty">The booth is empty.</td></tr>`
            }
          </tbody>
        </table></div>
      </article>
    `;

    const grab = () => {
      state.studio.topic = document.getElementById("st-topic").value;
      state.studio.audience = document.getElementById("st-audience").value;
      state.studio.tone = document.getElementById("st-tone").value;
      state.studio.duration = document.getElementById("st-duration").value;
      state.studio.script = document.getElementById("st-script-text").value;
      state.studio.rate = Number(document.getElementById("st-rate").value);
      state.studio.pitch = Number(document.getElementById("st-pitch").value);
    };

    document.getElementById("voice-grid").onclick = (event) => {
      const node = event.target.closest(".voice");
      if (!node) return;
      grab();
      state.studio.voice_id = node.dataset.voice;
      renderStudio();
    };
    document.getElementById("st-rate").oninput = document.getElementById("st-pitch").oninput = () => {
      grab();
      document.querySelectorAll(".field span")[0];
    };
    document.getElementById("st-script").onclick = async () => {
      grab();
      if (!state.studio.topic.trim()) return toast("A topic, please.", "err");
      const btn = document.getElementById("st-script");
      btn.disabled = true;
      btn.textContent = "Composing…";
      try {
        const result = await api("/api/ai/script", {
          method: "POST",
          body: state.studio,
        });
        state.studio.script = result.script || "";
        toast(result.provider === "gemini" ? "Gemini delivered the script." : "Atelier script is ready.");
        await renderStudio();
      } catch (err) {
        toast(err.message, "err");
      } finally {
        btn.disabled = false;
      }
    };
    document.getElementById("st-meta").onclick = async () => {
      grab();
      if (!state.studio.topic.trim()) return toast("A topic, please.", "err");
      try {
        const meta = await api("/api/ai/generate", { method: "POST", body: state.studio });
        openMetaPreview(meta);
      } catch (err) {
        toast(err.message, "err");
      }
    };
    document.getElementById("st-render").onclick = async () => {
      grab();
      if (!state.studio.script.trim()) return toast("Compose or paste a script first.", "err");
      const btn = document.getElementById("st-render");
      btn.disabled = true;
      btn.textContent = "Rendering…";
      try {
        const job = await api("/api/studio/render", {
          method: "POST",
          body: {
            ...state.studio,
            rate: `${state.studio.rate >= 0 ? "+" : ""}${state.studio.rate}%`,
            pitch: `${state.studio.pitch >= 0 ? "+" : ""}${state.studio.pitch}Hz`,
          },
        });
        state.studio.job = job;
        toast("Voiceover sealed.");
        await renderStudio();
      } catch (err) {
        toast(err.message, "err");
        btn.disabled = false;
        btn.textContent = "Render voiceover";
      }
    };
    const qbtn = document.getElementById("st-queue");
    if (qbtn) {
      qbtn.onclick = async () => {
        if (!state.studio.job) return;
        await api(`/api/studio/jobs/${state.studio.job.id}/queue`, { method: "POST" });
        toast("Moved to the queue.");
        navigate("queue");
      };
    }
  }

  function openMetaPreview(meta) {
    modal(`
      <h3>${esc(meta.title || "Untitled")}</h3>
      <p style="white-space:pre-wrap;color:var(--muted)">${esc(meta.description || "")}</p>
      <p style="margin-top:12px">${esc(meta.hashtags || "")}</p>
    `);
  }

  async function renderQueue() {
    const data = await api(`/api/queue?status=${encodeURIComponent(state.filter)}&q=${encodeURIComponent(state.search)}`);
    state.queue = data.items || [];
    const rows = state.queue
      .map(
        (item) => `<tr data-id="${item.id}">
          <td>${esc(item.title || item.filename)}</td>
          <td>${badge(item.media_type || "video")}</td>
          <td>${esc(item.duration)}</td>
          <td>${badge(item.status)}</td>
          <td><div class="progress"><span style="width:${Number(item.progress || 0)}%"></span></div></td>
          <td>
            <div class="actions">
              <button class="ghost" data-edit="${item.id}">Edit</button>
              <button class="danger" data-del="${item.id}">Remove</button>
            </div>
          </td>
        </tr>`
      )
      .join("");
    view().innerHTML = `
      <div class="drop" id="drop">
        <img src="/static/img/empty-queue.jpg" alt="" />
        <h3>Drop masters into the house</h3>
        <p>Video or audio — mp4, mov, mkv, mp3, wav. Double-click a row later to dress it in metadata.</p>
        <div class="actions" style="justify-content:center;margin-top:12px">
          <button class="btn" id="pick">Select files</button>
          <button class="danger" id="clear">Clear queue</button>
        </div>
        <input id="file" type="file" multiple hidden accept="video/*,audio/*" />
      </div>
      <div class="filters">
        ${["all", "Waiting", "Preparing", "Uploading", "Uploaded", "Failed"]
          .map(
            (name) =>
              `<button class="chip ${state.filter === name ? "on" : ""}" data-filter="${name}">${name}</button>`
          )
          .join("")}
      </div>
      <article class="card">
        <div class="table-wrap"><table>
          <thead><tr><th>Title</th><th>Kind</th><th>Length</th><th>Status</th><th>Progress</th><th></th></tr></thead>
          <tbody>${rows || `<tr><td colspan="6" class="empty">The queue is a blank marble desk.</td></tr>`}</tbody>
        </table></div>
      </article>
    `;
    const drop = document.getElementById("drop");
    const file = document.getElementById("file");
    const sendFiles = async (list) => {
      if (!list.length) return;
      const body = new FormData();
      [...list].forEach((f) => body.append("files", f));
      try {
        await api("/api/queue/upload", { method: "POST", body });
        toast("Ingested into the queue.");
        await renderQueue();
      } catch (err) {
        toast(err.message, "err");
      }
    };
    drop.ondragover = (e) => {
      e.preventDefault();
      drop.classList.add("over");
    };
    drop.ondragleave = () => drop.classList.remove("over");
    drop.ondrop = (e) => {
      e.preventDefault();
      drop.classList.remove("over");
      sendFiles(e.dataTransfer.files);
    };
    document.getElementById("pick").onclick = () => file.click();
    file.onchange = () => sendFiles(file.files);
    document.getElementById("clear").onclick = async () => {
      if (!confirm("Clear the entire queue?")) return;
      await api("/api/queue/clear", { method: "POST" });
      await renderQueue();
    };
    view().querySelectorAll("[data-filter]").forEach((chip) => {
      chip.onclick = () => {
        state.filter = chip.dataset.filter;
        renderQueue();
      };
    });
    view().querySelectorAll("[data-edit]").forEach((btn) => {
      btn.onclick = () => openEditor(Number(btn.dataset.edit));
    });
    view().querySelectorAll("[data-del]").forEach((btn) => {
      btn.onclick = async () => {
        await api(`/api/queue/${btn.dataset.del}`, { method: "DELETE" });
        await renderQueue();
      };
    });
  }

  async function openEditor(id) {
    const item = await api(`/api/queue/${id}`);
    modal(`
      <h3>Dress the piece</h3>
      <div class="composer">
        <div class="field"><span>Title</span><input id="m-title" value="${esc(item.title || "")}" /></div>
        <div class="field"><span>Description</span><textarea id="m-desc">${esc(item.description || "")}</textarea></div>
        <div class="field"><span>Hashtags</span><textarea id="m-hash">${esc(item.hashtags || "")}</textarea></div>
        <div class="field"><span>Script</span><textarea id="m-script">${esc(item.script || "")}</textarea></div>
        <div class="grid two">
          <div class="field"><span>Privacy</span>
            <select id="m-privacy">${["private", "unlisted", "public"]
              .map((p) => `<option ${p === (item.privacy || "private") ? "selected" : ""}>${p}</option>`)
              .join("")}</select>
          </div>
          <div class="field"><span>Voice</span><input id="m-voice" value="${esc(item.voice_id || "")}" /></div>
        </div>
        <div class="actions">
          <button class="btn" id="m-ai">Generate with AI</button>
          <button class="ghost" id="m-save">Save</button>
        </div>
      </div>
    `);
    document.getElementById("m-save").onclick = async () => {
      await api(`/api/queue/${id}`, {
        method: "PUT",
        body: {
          title: document.getElementById("m-title").value,
          description: document.getElementById("m-desc").value,
          hashtags: document.getElementById("m-hash").value,
          script: document.getElementById("m-script").value,
          privacy: document.getElementById("m-privacy").value,
          voice_id: document.getElementById("m-voice").value,
        },
      });
      closeModal();
      toast("Metadata saved.");
      renderQueue();
    };
    document.getElementById("m-ai").onclick = async () => {
      const topic = document.getElementById("m-title").value || item.filename;
      const meta = await api("/api/ai/generate", {
        method: "POST",
        body: { topic, audience: "", tone: "Professional" },
      });
      document.getElementById("m-title").value = meta.title || "";
      document.getElementById("m-desc").value = meta.description || "";
      document.getElementById("m-hash").value = meta.hashtags || "";
      toast("AI dressed the copy.");
    };
  }

  async function renderUploads() {
    const data = await api("/api/uploads");
    const rows = (data.items || [])
      .map(
        (item) => `<tr>
          <td>${esc(item.title || item.filename)}</td>
          <td>${esc(item.privacy || "private")}</td>
          <td>${badge(item.status)}</td>
          <td><div class="progress"><span style="width:${Number(item.progress || 0)}%"></span></div></td>
          <td><button class="btn" data-up="${item.id}">Publish</button></td>
        </tr>`
      )
      .join("");
    view().innerHTML = `
      <article class="card">
        <div class="actions" style="margin-bottom:16px">
          <button class="btn" id="up-all">Publish all ready pieces</button>
          <button class="ghost" id="up-refresh">Refresh desk</button>
        </div>
        <p style="color:var(--muted);margin-bottom:14px">If YouTube is not connected, LuxeFlow seals a demo publish so you can still rehearse the pipeline.</p>
        <div class="table-wrap"><table>
          <thead><tr><th>Piece</th><th>Privacy</th><th>Status</th><th>Progress</th><th></th></tr></thead>
          <tbody>${rows || `<tr><td colspan="5" class="empty">Nothing is waiting at the release desk.</td></tr>`}</tbody>
        </table></div>
      </article>
    `;
    document.getElementById("up-all").onclick = async () => {
      const result = await api("/api/uploads/start-all", { method: "POST" });
      toast(`Publishing ${result.count} piece(s).`);
      setTimeout(renderUploads, 1200);
    };
    document.getElementById("up-refresh").onclick = renderUploads;
    view().querySelectorAll("[data-up]").forEach((btn) => {
      btn.onclick = async () => {
        await api(`/api/uploads/${btn.dataset.up}/start`, { method: "POST" });
        toast("Publish started.");
        setTimeout(renderUploads, 1000);
      };
    });
  }

  async function renderAI() {
    view().innerHTML = `
      <section class="grid two">
        <article class="card composer">
          <h3>AI Lab</h3>
          <div class="field"><span>Topic</span><input id="ai-topic" placeholder="Why silence is a branding tool" /></div>
          <div class="field"><span>Audience</span><input id="ai-aud" placeholder="Creative directors" /></div>
          <div class="field"><span>Tone</span>
            <select id="ai-tone">
              <option>Professional</option><option>Friendly</option><option>Educational</option>
              <option>Exciting</option><option>Storytelling</option><option>Cinematic</option>
            </select>
          </div>
          <div class="actions">
            <button class="btn" id="ai-run">Generate package</button>
            <button class="ghost" id="ai-script">Script only</button>
          </div>
        </article>
        <article class="card" id="ai-out">
          <p class="empty">Titles, descriptions, hashtags and hooks will land here.</p>
        </article>
      </section>
    `;
    const payload = () => ({
      topic: document.getElementById("ai-topic").value,
      audience: document.getElementById("ai-aud").value,
      tone: document.getElementById("ai-tone").value,
    });
    document.getElementById("ai-run").onclick = async () => {
      const body = payload();
      if (!body.topic.trim()) return toast("Topic required.", "err");
      const meta = await api("/api/ai/generate", { method: "POST", body });
      document.getElementById("ai-out").innerHTML = `
        <p class="eyebrow">${esc(meta.provider || "atelier")}</p>
        <h3>${esc(meta.title)}</h3>
        <p style="white-space:pre-wrap;margin:12px 0">${esc(meta.description)}</p>
        <p>${esc(meta.hashtags)}</p>
        <p style="margin-top:12px;color:var(--muted)">${esc(meta.hook || "")}</p>
      `;
    };
    document.getElementById("ai-script").onclick = async () => {
      const body = payload();
      if (!body.topic.trim()) return toast("Topic required.", "err");
      const result = await api("/api/ai/script", { method: "POST", body });
      document.getElementById("ai-out").innerHTML = `
        <p class="eyebrow">Spoken script</p>
        <h3>${esc(result.title || body.topic)}</h3>
        <p style="white-space:pre-wrap;margin-top:12px">${esc(result.script)}</p>
      `;
    };
  }

  async function renderAnalytics() {
    const data = await api("/api/analytics");
    const stats = data.stats || {};
    const max = Math.max(...(data.by_status || []).map((r) => r.n), 1);
    const bars = (data.by_status || [])
      .map(
        (row) => `<div class="bar-row"><span>${esc(row.status)}</span><div class="bar"><span style="width:${(row.n / max) * 100}%"></span></div><b>${row.n}</b></div>`
      )
      .join("") || `<p class="empty">No movement yet.</p>`;
    const days = (data.timeline || [])
      .map((row) => `<div class="bar-row"><span>${esc(row.day || "")}</span><div class="bar"><span style="width:${Math.min(100, row.n * 12)}%"></span></div><b>${row.n}</b></div>`)
      .join("");
    view().innerHTML = `
      <section class="grid three">
        <article class="card">
          <h3>Success cut</h3>
          <div class="ring" style="--p:${stats.success_rate || 0}"><b>${stats.success_rate || 0}%</b></div>
          <p class="empty">${stats.uploaded || 0} published of ${stats.total_videos || 0}</p>
        </article>
        <article class="card">
          <h3>By status</h3>
          <div class="bars">${bars}</div>
        </article>
        <article class="card">
          <h3>Intake calendar</h3>
          <div class="bars">${days || `<p class="empty">No dated intake yet.</p>`}</div>
          <p class="sub" style="margin-top:12px;color:var(--muted)">${data.studio_jobs || 0} studio renders on file</p>
        </article>
      </section>
    `;
  }

  async function renderSettings() {
    const data = await api("/api/settings");
    view().innerHTML = `
      <section class="grid two">
        <article class="card composer">
          <h3>Maison preferences</h3>
          <div class="field"><span>Gemini API key</span><input id="s-key" type="password" value="${esc(data.gemini_api_key || "")}" placeholder="Leave blank to stay in atelier mode" /></div>
          <div class="field"><span>Model</span><input id="s-model" value="${esc(data.gemini_model || "gemini-2.5-flash")}" /></div>
          <div class="field"><span>Default privacy</span>
            <select id="s-priv">${["private", "unlisted", "public"]
              .map((p) => `<option ${p === data.default_privacy ? "selected" : ""}>${p}</option>`)
              .join("")}</select>
          </div>
          <div class="field"><span>Default voice</span><input id="s-voice" value="${esc(data.default_voice || "")}" /></div>
          <div class="field"><span>House name</span><input id="s-name" value="${esc(data.channel_name || "")}" placeholder="Your channel or show" /></div>
          <button class="btn" id="s-save">Save preferences</button>
        </article>
        <article class="card">
          <h3>Connections</h3>
          <div class="status-list">
            <div><span>YouTube</span><strong>${data.youtube_connected ? "Connected" : "Not connected"}</strong></div>
            <div><span>Gemini</span><strong>${data.gemini_configured ? "Key on file" : "Atelier fallback"}</strong></div>
            <div><span>Storage</span><strong>${esc(data.storage)}</strong></div>
            <div><span>Version</span><strong>${esc(data.version)}</strong></div>
          </div>
          <p style="color:var(--muted);margin:16px 0">Place <code>client_secret.json</code> in the project root to enable true YouTube OAuth. Until then, publishing uses a labelled demo seal.</p>
          <button class="danger" id="s-logout">Clear YouTube session</button>
        </article>
      </section>
    `;
    document.getElementById("s-save").onclick = async () => {
      await api("/api/settings", {
        method: "PUT",
        body: {
          gemini_api_key: document.getElementById("s-key").value,
          gemini_model: document.getElementById("s-model").value,
          default_privacy: document.getElementById("s-priv").value,
          default_voice: document.getElementById("s-voice").value,
          channel_name: document.getElementById("s-name").value,
        },
      });
      toast("Preferences folded away.");
    };
    document.getElementById("s-logout").onclick = async () => {
      await api("/api/youtube/logout", { method: "POST" });
      toast("YouTube session cleared.");
      renderSettings();
    };
  }

  async function renderLogs() {
    const data = await api("/api/logs");
    const lines = (data.lines || [])
      .map((line) => {
        const cls = line.includes("ERROR") ? "log-error" : line.includes("WARNING") ? "log-warn" : "";
        return `<div class="${cls}">${esc(line)}</div>`;
      })
      .join("");
    view().innerHTML = `
      <article class="card">
        <p class="eyebrow">${esc(data.path || "")}</p>
        <div class="logs">${lines || "The journal has no lines yet."}</div>
      </article>
    `;
  }

  function modal(html) {
    const root = document.getElementById("modal-root");
    root.innerHTML = `<div class="modal-back"><div class="modal">${html}<div class="actions" style="margin-top:16px"><button class="ghost" id="modal-x">Close</button></div></div></div>`;
    document.getElementById("modal-x").onclick = closeModal;
    root.querySelector(".modal-back").onclick = (e) => {
      if (e.target.classList.contains("modal-back")) closeModal();
    };
  }
  function closeModal() {
    document.getElementById("modal-root").innerHTML = "";
  }

  function tickClock() {
    const now = new Date();
    document.getElementById("clock").textContent = now.toTimeString().slice(0, 5);
  }

  function connectEvents() {
    try {
      const src = new EventSource("/api/events");
      src.onmessage = (event) => {
        const payload = JSON.parse(event.data || "{}");
        if (payload.stats && state.page === "dashboard") {
          /* live pulse only — full rerender would steal focus */
        }
        const live = document.getElementById("live-label");
        if (live) live.textContent = payload.time ? `Live · ${payload.time}` : "Atelier online";
      };
      src.onerror = () => {
        document.getElementById("live-dot")?.classList.remove("live");
      };
    } catch (_) {
      /* ignore */
    }
  }

  function boot() {
    renderNav();
    const hash = location.hash.replace("#/", "") || "dashboard";
    state.page = NAV.some((n) => n.id === hash) ? hash : "dashboard";
    document.getElementById("refresh-btn").onclick = render;
    document.getElementById("global-search").onkeydown = (e) => {
      if (e.key === "Enter") {
        state.search = e.target.value;
        state.filter = "all";
        navigate("queue");
      }
    };
    window.onhashchange = () => {
      const id = location.hash.replace("#/", "");
      if (NAV.some((n) => n.id === id) && id !== state.page) navigate(id);
    };
    tickClock();
    setInterval(tickClock, 15000);
    connectEvents();
    navigate(state.page);
    api("/api/health")
      .then((h) => {
        document.getElementById("version-label").textContent = `v${h.version}`;
      })
      .catch(() => {});
  }

  boot();
})();
