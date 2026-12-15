let currentSlug = null;
let currentLesson = null;
let activeTaskTabId = null;
let taskTabsList = [];
let taskStatuses = {};
const cmdHistory = [];
let histIdx = -1;

async function api(url, method = "GET", body = null) {
  const opts = { method, headers: {} };
  if (body) {
    opts.headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }
  const resp = await fetch(url, opts);
  return await resp.json();
}

function setStep(step) {
  document.querySelectorAll(".step-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.step === step);
  });
  document.getElementById("panel-theory").classList.toggle("active", step === "theory");
  document.getElementById("panel-practice").classList.toggle("active", step === "practice");
}

document.querySelectorAll(".step-btn").forEach((btn) => {
  btn.addEventListener("click", () => setStep(btn.dataset.step));
});

async function loadCurriculum() {
  const data = await api("/api/curriculum");
  const nav = document.getElementById("curriculum-nav");
  nav.innerHTML = "";

  let totalLabs = 0;
  let doneLabs = 0;

  data.modules.forEach((mod) => {
    const group = document.createElement("div");
    group.className = "mod-group";

    const title = document.createElement("div");
    title.className = "mod-title";
    title.textContent = mod.title;
    group.appendChild(title);

    mod.lessons.forEach((lsn) => {
      totalLabs += 1;
      if (lsn.progress.lab_done) doneLabs += 1;

      const item = document.createElement("div");
      item.className = "lesson-link" + (lsn.slug === currentSlug ? " active" : "");
      item.dataset.slug = lsn.slug;

      const label = document.createElement("span");
      label.textContent = lsn.title;

      const dot = document.createElement("span");
      dot.className = "badge-dot";
      if (lsn.progress.lab_done) dot.classList.add("done");
      else if (lsn.progress.theory_done || lsn.progress.quiz_done) dot.classList.add("theory");

      item.appendChild(label);
      item.appendChild(dot);
      item.addEventListener("click", () => selectLesson(lsn.slug));
      group.appendChild(item);
    });

    nav.appendChild(group);
  });

  document.getElementById("global-progress-text").textContent = `Прогресс: ${doneLabs} / ${totalLabs} лаб`;
  const pct = totalLabs ? Math.round((doneLabs / totalLabs) * 100) : 0;
  document.getElementById("global-progress-fill").style.width = `${pct}%`;
}

function renderContainers(containers) {
  const box = document.getElementById("containers-status");
  box.innerHTML = "";
  (containers || []).forEach((c) => {
    const pill = document.createElement("span");
    const up = (c.state || "").toLowerCase() === "running";
    pill.className = "ct-pill" + (up ? " up" : "");
    pill.textContent = `${c.service}: ${c.state || "stopped"}`;
    box.appendChild(pill);
  });
}

async function selectLesson(slug) {
  currentSlug = slug;
  window.location.hash = slug;
  document.querySelectorAll(".lesson-link").forEach((el) => {
    el.classList.toggle("active", el.dataset.slug === slug);
  });

  const data = await api(`/api/lesson/${encodeURIComponent(slug)}`);
  currentLesson = data.lesson;

  document.getElementById("module-crumb").textContent = data.module.title;
  document.getElementById("lesson-title").textContent = data.lesson.title;
  document.getElementById("module-overview-body").innerHTML = data.module.theory_overview;
  document.getElementById("lesson-theory-body").innerHTML = data.lesson.theory_html;
  document.getElementById("lab-dir-label").textContent = data.lesson.lab_dir;

  taskStatuses = {};
  setupPracticeTabs(data.lesson);

  renderContainers(data.lesson.containers);
  document.getElementById("nat-simulator").classList.toggle("hidden", data.lesson.interactive_sim !== "nat");

  const qContainer = document.getElementById("quiz-container");
  qContainer.innerHTML = "";
  document.getElementById("quiz-feedback").innerHTML = "";
  (data.lesson.quiz || []).forEach((q, idx) => {
    const qDiv = document.createElement("div");
    qDiv.className = "quiz-q";
    qDiv.dataset.qid = q.id;

    const qTitle = document.createElement("div");
    qTitle.className = "quiz-q-title";
    qTitle.textContent = `${idx + 1}. ${q.question}`;
    qDiv.appendChild(qTitle);

    q.options.forEach((opt, optIdx) => {
      const lbl = document.createElement("label");
      lbl.className = "quiz-opt";
      const radio = document.createElement("input");
      radio.type = "radio";
      radio.name = `quiz-${q.id}`;
      radio.value = String(optIdx);
      const span = document.createElement("span");
      span.textContent = opt;
      lbl.appendChild(radio);
      lbl.appendChild(span);
      qDiv.appendChild(lbl);
    });

    const exp = document.createElement("div");
    exp.className = "q-exp hidden";
    qDiv.appendChild(exp);
    qContainer.appendChild(qDiv);
  });

  const tSel = document.getElementById("terminal-target");
  tSel.innerHTML = "";
  (data.lesson.targets || ["host"]).forEach((t) => {
    const opt = document.createElement("option");
    opt.value = t;
    opt.textContent = t;
    tSel.appendChild(opt);
  });

  const vb = document.getElementById("verify-banner");
  vb.classList.add("hidden");
  vb.textContent = "";

  setStep("theory");
  loadCurriculum();
}

document.getElementById("quiz-submit").addEventListener("click", async () => {
  if (!currentSlug) return;
  const answers = {};
  document.querySelectorAll("#quiz-container .quiz-q").forEach((qDiv) => {
    const qid = qDiv.dataset.qid;
    const checked = qDiv.querySelector("input[type=radio]:checked");
    if (checked) answers[qid] = Number(checked.value);
  });
  const res = await api("/api/quiz/check", "POST", { slug: currentSlug, answers });
  (res.results || []).forEach((r) => {
    const qDiv = document.querySelector(`.quiz-q[data-qid="${r.id}"]`);
    const exp = qDiv.querySelector(".q-exp");
    exp.classList.remove("hidden", "ok", "bad");
    exp.classList.add(r.correct ? "ok" : "bad");
    exp.textContent = (r.correct ? "Верно! " : "Не совсем: ") + r.explanation;
  });
  const fb = document.getElementById("quiz-feedback");
  fb.textContent = res.all_correct
    ? "Все ответы верны! Можно переходить к практике."
    : "Есть ошибки — посмотри пояснения выше и попробуй снова.";
  loadCurriculum();
});

document.getElementById("go-practice-btn").addEventListener("click", async () => {
  if (currentSlug) {
    await api("/api/theory/complete", "POST", { slug: currentSlug });
    loadCurriculum();
  }
  setStep("practice");
});

function appendTerminal(text, cls = "") {
  const out = document.getElementById("terminal-output");
  const div = document.createElement("div");
  if (cls) div.className = cls;
  div.textContent = text;
  out.appendChild(div);
  out.scrollTop = out.scrollHeight;
}

document.getElementById("btn-start-lab").addEventListener("click", async (e) => {
  if (!currentSlug) return;
  const btn = e.currentTarget;
  btn.disabled = true;
  appendTerminal(`>>> Запуск стенда (${currentLesson.lab_dir})...`, "term-cmd");
  const res = await api("/api/lab/start", "POST", { slug: currentSlug });
  if (res.stdout) appendTerminal(res.stdout);
  if (res.stderr) appendTerminal(res.stderr, res.ok ? "term-dim" : "term-err");
  renderContainers(res.containers);
  btn.disabled = false;
});

document.getElementById("btn-stop-lab").addEventListener("click", async (e) => {
  if (!currentSlug) return;
  const btn = e.currentTarget;
  btn.disabled = true;
  appendTerminal(`>>> Остановка стенда (${currentLesson.lab_dir})...`, "term-cmd");
  const res = await api("/api/lab/stop", "POST", { slug: currentSlug });
  if (res.stdout) appendTerminal(res.stdout);
  if (res.stderr) appendTerminal(res.stderr, "term-dim");
  renderContainers(res.containers);
  btn.disabled = false;
});

document.getElementById("btn-verify-lab").addEventListener("click", async (e) => {
  if (!currentSlug) return;
  const btn = e.currentTarget;
  btn.disabled = true;
  const vb = document.getElementById("verify-banner");
  vb.className = "verify-banner";
  vb.textContent = "Запуск проверки...";

  const res = await api("/api/lab/verify", "POST", { slug: currentSlug });
  vb.classList.add(res.ok ? "ok" : "fail");
  const fullOut = [res.stdout, res.stderr].filter(Boolean).join("\n") || `Exit code: ${res.exit_code}`;
  vb.textContent = fullOut;
  updateTaskStatusesFromVerify(fullOut);
  renderContainers(res.containers);
  loadCurriculum();
  btn.disabled = false;
});

function setupPracticeTabs(lesson) {
  const sec = lesson.practice_sections || { intro_html: "", tasks: [], extra_html: "" };
  document.getElementById("lab-intro-body").innerHTML = sec.intro_html || "";

  taskTabsList = [];
  (sec.tasks || []).forEach((t) => {
    const inlineHint = t.hints_html
      ? `<div class="task-inline-hint">${t.hints_html}</div>`
      : "";
    taskTabsList.push({
      id: `task-${t.num}`,
      num: t.num,
      label: t.tab_label,
      html: `<h3>${t.title_html || escapeHtml(t.title)}</h3>${t.body_html}${inlineHint}`,
    });
  });

  if (sec.extra_html) {
    taskTabsList.push({
      id: "extra",
      num: null,
      label: "Шпаргалка",
      html: sec.extra_html,
    });
  }

  taskTabsList.push({
    id: "all",
    num: null,
    label: "Все задания",
    html: lesson.readme_html,
  });

  if (lesson.hints_html && lesson.hints_html.trim()) {
    taskTabsList.push({
      id: "hints",
      num: null,
      label: "Все подсказки",
      html: `<h3>Подсказки</h3>${lesson.hints_html}`,
    });
  }

  activeTaskTabId = taskTabsList.length ? taskTabsList[0].id : null;
  renderTaskTabs();
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderTaskTabs() {
  const tabsEl = document.getElementById("task-tabs");
  const contentEl = document.getElementById("task-tab-content");
  const footerEl = document.getElementById("task-nav-footer");
  tabsEl.innerHTML = "";

  if (!taskTabsList.length) {
    contentEl.innerHTML = "";
    footerEl.classList.add("hidden");
    return;
  }

  taskTabsList.forEach((tab) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "task-tab-btn" + (tab.id === activeTaskTabId ? " active" : "");
    btn.textContent = tab.label;

    if (tab.num !== null && taskStatuses[tab.num]) {
      const st = document.createElement("span");
      st.className = "t-status " + taskStatuses[tab.num];
      st.textContent = taskStatuses[tab.num] === "pass" ? "✓" : "✗";
      btn.appendChild(st);
    }

    btn.addEventListener("click", () => {
      activeTaskTabId = tab.id;
      renderTaskTabs();
    });
    tabsEl.appendChild(btn);
  });

  const idx = taskTabsList.findIndex((t) => t.id === activeTaskTabId);
  const current = taskTabsList[idx >= 0 ? idx : 0];
  contentEl.innerHTML = current.html;

  footerEl.classList.remove("hidden");
  const prevBtn = document.getElementById("btn-prev-task");
  const nextBtn = document.getElementById("btn-next-task");
  prevBtn.disabled = idx <= 0;
  nextBtn.disabled = idx >= taskTabsList.length - 1;
}

function updateTaskStatusesFromVerify(output) {
  const nextStatuses = {};
  output.split("\n").forEach((line) => {
    const mPass = line.match(/^\[PASS\]\s+Задача\s+(\d+)/);
    const mFail = line.match(/^\[FAIL\]\s+Задача\s+(\d+)/);
    if (mPass) nextStatuses[Number(mPass[1])] = "pass";
    if (mFail) nextStatuses[Number(mFail[1])] = "fail";
  });
  taskStatuses = nextStatuses;
  renderTaskTabs();
}

document.getElementById("btn-prev-task").addEventListener("click", () => {
  const idx = taskTabsList.findIndex((t) => t.id === activeTaskTabId);
  if (idx > 0) {
    activeTaskTabId = taskTabsList[idx - 1].id;
    renderTaskTabs();
  }
});

document.getElementById("btn-next-task").addEventListener("click", () => {
  const idx = taskTabsList.findIndex((t) => t.id === activeTaskTabId);
  if (idx >= 0 && idx < taskTabsList.length - 1) {
    activeTaskTabId = taskTabsList[idx + 1].id;
    renderTaskTabs();
  }
});

const termInput = document.getElementById("terminal-input");
termInput.addEventListener("keydown", (e) => {
  if (e.key === "ArrowUp" && cmdHistory.length) {
    histIdx = Math.max(0, histIdx - 1);
    termInput.value = cmdHistory[histIdx] || "";
    e.preventDefault();
  } else if (e.key === "ArrowDown" && cmdHistory.length) {
    histIdx = Math.min(cmdHistory.length, histIdx + 1);
    termInput.value = cmdHistory[histIdx] || "";
    e.preventDefault();
  }
});

document.getElementById("terminal-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!currentSlug) return;
  const cmd = termInput.value.trim();
  if (!cmd) return;
  cmdHistory.push(cmd);
  histIdx = cmdHistory.length;
  termInput.value = "";

  const target = document.getElementById("terminal-target").value;
  appendTerminal(`[${target}]$ ${cmd}`, "term-cmd");
  const res = await api("/api/terminal/exec", "POST", { slug: currentSlug, target, command: cmd });
  if (res.stdout) appendTerminal(res.stdout);
  if (res.stderr) appendTerminal(res.stderr, "term-err");
});

function classifyIp(ipStr) {
  const parts = ipStr.trim().split(".");
  if (parts.length !== 4 || parts.some((p) => !/^\d+$/.test(p) || Number(p) < 0 || Number(p) > 255)) {
    return { valid: false, label: "Некорректный IPv4-адрес", detail: "Ожидается 4 октета от 0 до 255." };
  }
  const [a, b] = parts.map(Number);
  if (a === 127) return { valid: true, label: "Loopback (127.0.0.0/8)", detail: "Локальный интерфейс хоста. Пакеты не покидают ОС." };
  if (a === 10) return { valid: true, label: "Private — RFC 1918 (10.0.0.0/8)", detail: "Приватный адрес. Не маршрутизируется в интернете, используется в VPC и LAN." };
  if (a === 172 && b >= 16 && b <= 31) return { valid: true, label: "Private — RFC 1918 (172.16.0.0/12)", detail: "Приватный адрес (часто используется сетями Docker bridge)." };
  if (a === 192 && b === 168) return { valid: true, label: "Private — RFC 1918 (192.168.0.0/16)", detail: "Приватный адрес домашних и офисных сетей." };
  if (a === 100 && b >= 64 && b <= 127) return { valid: true, label: "CGNAT — RFC 6598 (100.64.0.0/10)", detail: "Адрес провайдерского NAT (Carrier-Grade NAT) или overlay-VPN." };
  if (a === 169 && b === 254) return { valid: true, label: "Link-Local / Metadata (169.254.0.0/16)", detail: "APIPA или IP сервиса метаданных облаков (169.254.169.254)." };
  return { valid: true, label: "Public IPv4", detail: "Публичный маршрутизируемый в интернете адрес." };
}

function updateIpSim(ip) {
  document.getElementById("sim-ip-input").value = ip;
  const r = classifyIp(ip);
  document.getElementById("sim-ip-result").innerHTML = `<strong>${r.label}</strong><br><span class="muted">${r.detail}</span>`;
}

document.getElementById("sim-ip-btn").addEventListener("click", () => updateIpSim(document.getElementById("sim-ip-input").value));
document.querySelectorAll(".sim-presets .chip").forEach((c) => {
  c.addEventListener("click", () => updateIpSim(c.dataset.ip));
});

document.getElementById("sim-nat-run").addEventListener("click", () => {
  const mode = document.getElementById("sim-nat-mode").value;
  const box = document.getElementById("sim-nat-trace");
  if (mode === "snat") {
    box.innerHTML = [
      "1. <b>LAN Client:</b> src=<code>10.10.20.10:54321</code> -> dst=<code>172.30.0.50:8080</code>",
      "2. <b>Router POSTROUTING (MASQUERADE):</b> src=<code>172.30.0.2:41005</code> -> dst=<code>172.30.0.50:8080</code>",
      "3. <b>External Server:</b> видит клиента как <code>172.30.0.2</code> и отвечает на него.",
      "4. <b>Router conntrack:</b> восстанавливает dst=<code>10.10.20.10:54321</code> и доставляет ответ клиенту."
    ].join("<br>");
  } else {
    box.innerHTML = [
      "1. <b>External Client:</b> src=<code>172.30.0.50:39812</code> -> dst=<code>172.30.0.2:9090</code>",
      "2. <b>Router PREROUTING (DNAT):</b> src=<code>172.30.0.50:39812</code> -> dst=<code>10.10.20.10:8000</code>",
      "3. <b>LAN Service:</b> обрабатывает запрос на :8000 и шлёт ответ через шлюз <code>10.10.20.2</code>.",
      "4. <b>Router conntrack:</b> подменяет обратный src на <code>172.30.0.2:9090</code>."
    ].join("<br>");
  }
});

updateIpSim("10.10.20.10");
(async () => {
  await loadCurriculum();
  const initialSlug = (window.location.hash || "").replace(/^#/, "") || "nat-i-privatnye-adresa";
  await selectLesson(initialSlug);
})();

