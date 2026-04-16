/**
 * dashboard.js — Projects list page logic
 */

requireAuth();

/* ── Bootstrap user info in sidebar ──────────────────────── */

const user = getCurrentUser();
if (user) {
  document.getElementById("user-name").textContent   = user.username || "You";
  document.getElementById("user-avatar").textContent = (user.username || "U")[0].toUpperCase();
}

document.getElementById("logout-btn").addEventListener("click", () => {
  clearAuth();
  window.location.href = "index.html";
});

/* ── Load projects ────────────────────────────────────────── */

const loadingEl   = document.getElementById("projects-loading");
const emptyEl     = document.getElementById("projects-empty");
const gridEl      = document.getElementById("projects-grid");

async function loadProjects() {
  loadingEl.classList.remove("hidden");
  emptyEl.classList.add("hidden");
  gridEl.classList.add("hidden");

  try {
    const data = await api.get("/projects/");
    // Support both { results: [...] } (DRF pagination) and plain array
    const projects = Array.isArray(data) ? data : (data.results || []);

    loadingEl.classList.add("hidden");

    if (projects.length === 0) {
      emptyEl.classList.remove("hidden");
      return;
    }

    gridEl.innerHTML = projects.map(renderProjectCard).join("");
    gridEl.classList.remove("hidden");

    // Attach click handlers
    gridEl.querySelectorAll(".project-card").forEach(card => {
      card.addEventListener("click", () => {
        const id  = card.dataset.id;
        const key = card.dataset.key;
        const name= card.dataset.name;
        window.location.href = `project.html?id=${id}&key=${encodeURIComponent(key)}&name=${encodeURIComponent(name)}`;
      });
    });
  } catch (err) {
    loadingEl.classList.add("hidden");
    gridEl.innerHTML = `<div class="form-error">${err.message}</div>`;
    gridEl.classList.remove("hidden");
  }
}

function renderProjectCard(p) {
  const date = p.created_at ? new Date(p.created_at).toLocaleDateString() : "";
  return `
    <div class="project-card" data-id="${p.id}" data-key="${escHtml(p.key)}" data-name="${escHtml(p.name)}">
      <span class="project-card-key">${escHtml(p.key)}</span>
      <div class="project-card-name">${escHtml(p.name)}</div>
      <div class="project-card-desc">${escHtml(p.description || "No description.")}</div>
      <div class="project-card-footer">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>
        </svg>
        ${escHtml(date)}
      </div>
    </div>`;
}

/* ── New project modal ────────────────────────────────────── */

const modal       = document.getElementById("new-project-modal");
const form        = document.getElementById("new-project-form");
const projKeyInput= document.getElementById("proj-key");

function openModal()  { modal.classList.remove("hidden"); }
function closeModal() { modal.classList.add("hidden"); form.reset(); setFormError(""); }

document.getElementById("new-project-btn").addEventListener("click", openModal);
document.getElementById("empty-new-project-btn").addEventListener("click", openModal);
document.getElementById("close-project-modal").addEventListener("click", closeModal);
document.getElementById("cancel-project-modal").addEventListener("click", closeModal);
modal.addEventListener("click", e => { if (e.target === modal) closeModal(); });

// Auto-uppercase the key field
projKeyInput.addEventListener("input", () => {
  projKeyInput.value = projKeyInput.value.toUpperCase().replace(/[^A-Z0-9]/g, "");
});

// Auto-suggest key from name
document.getElementById("proj-name").addEventListener("input", (e) => {
  if (projKeyInput.dataset.edited) return;
  const words = e.target.value.trim().split(/\s+/);
  const key   = words.map(w => w[0] || "").join("").toUpperCase().slice(0, 6);
  projKeyInput.value = key;
});

projKeyInput.addEventListener("input", () => { projKeyInput.dataset.edited = "1"; });

function setFormError(msg) {
  const el = document.getElementById("project-form-error");
  el.textContent = msg;
  el.classList.toggle("hidden", !msg);
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  setFormError("");

  const btn     = form.querySelector("button[type=submit]");
  const text    = btn.querySelector(".btn-text");
  const spinner = btn.querySelector(".btn-spinner");
  btn.disabled  = true;
  text.classList.add("hidden");
  spinner.classList.remove("hidden");

  try {
    await api.post("/projects/", {
      name:        document.getElementById("proj-name").value.trim(),
      key:         document.getElementById("proj-key").value.trim().toUpperCase(),
      description: document.getElementById("proj-desc").value.trim(),
    });

    closeModal();
    loadProjects();
  } catch (err) {
    setFormError(err.message);
    btn.disabled = false;
    text.classList.remove("hidden");
    spinner.classList.add("hidden");
  }
});

/* ── Utility ──────────────────────────────────────────────── */

function escHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

/* ── Init ─────────────────────────────────────────────────── */
loadProjects();
