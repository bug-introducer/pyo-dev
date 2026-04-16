/**
 * project.js — Kanban board page logic
 */

requireAuth();

/* ── Read project info from URL params ───────────────────── */

const params      = new URLSearchParams(window.location.search);
const projectId   = params.get("id");
const projectKey  = decodeURIComponent(params.get("key")  || "");
const projectName = decodeURIComponent(params.get("name") || "Project");

if (!projectId) {
  window.location.href = "dashboard.html";
}

/* ── Sidebar / header setup ──────────────────────────────── */

const user = getCurrentUser();
if (user) {
  document.getElementById("user-name").textContent   = user.username || "You";
  document.getElementById("user-avatar").textContent = (user.username || "U")[0].toUpperCase();
}

document.getElementById("logout-btn").addEventListener("click", () => {
  clearAuth();
  window.location.href = "index.html";
});

document.getElementById("sidebar-project-name").textContent = projectName;
document.getElementById("header-project-name").textContent  = projectName;
document.getElementById("board-title").textContent          = `${projectKey} Board`;
document.title = `TaskFlow — ${projectName}`;

/* ── Column definitions ──────────────────────────────────── */

const COLUMNS = [
  { status: "TODO",        label: "To Do"       },
  { status: "IN_PROGRESS", label: "In Progress" },
  { status: "IN_REVIEW",   label: "In Review"   },
  { status: "DONE",        label: "Done"        },
];

const PRIORITY_LABELS = {
  LOW: "Low", MEDIUM: "Medium", HIGH: "High", CRITICAL: "Critical"
};

/* ── In-memory task store ────────────────────────────────── */

let tasks = [];
let activeTaskId = null;

/* ── Load and render board ───────────────────────────────── */

const boardEl   = document.getElementById("kanban-board");
const loadingEl = document.getElementById("board-loading");

async function loadBoard() {
  loadingEl.classList.remove("hidden");
  boardEl.classList.add("hidden");

  try {
    // Try /projects/<id>/tasks/ (Flask) or /tasks/?project=<id> (Django)
    let data;
    try {
      data = await api.get(`/projects/${projectId}/tasks/`);
    } catch {
      data = await api.get(`/tasks/?project=${projectId}`);
    }

    tasks = Array.isArray(data) ? data : (data.results || []);

    loadingEl.classList.add("hidden");
    renderBoard();
    boardEl.classList.remove("hidden");
  } catch (err) {
    loadingEl.innerHTML = `<div class="form-error">${escHtml(err.message)}</div>`;
  }
}

function renderBoard() {
  boardEl.innerHTML = COLUMNS.map(col => {
    const colTasks = tasks.filter(t => t.status === col.status);
    return `
      <div class="kanban-column" data-status="${col.status}">
        <div class="kanban-column-header">
          <span class="kanban-column-title">${col.label}</span>
          <span class="kanban-column-count">${colTasks.length}</span>
        </div>
        <div class="kanban-cards" data-status="${col.status}">
          ${colTasks.map(renderTaskCard).join("")}
        </div>
      </div>`;
  }).join("");

  // Attach click handlers to cards
  boardEl.querySelectorAll(".task-card").forEach(card => {
    card.addEventListener("click", () => openTaskDetail(Number(card.dataset.id)));
  });
}

function renderTaskCard(task) {
  const key = `${projectKey}-${task.id}`;
  return `
    <div class="task-card" data-id="${task.id}">
      <div class="task-card-title">${escHtml(task.title)}</div>
      <div class="task-card-footer">
        <span class="task-card-key">${escHtml(key)}</span>
        <span class="priority-badge priority-${task.priority || 'MEDIUM'}">
          ${PRIORITY_LABELS[task.priority] || task.priority}
        </span>
      </div>
    </div>`;
}

/* ── Create task modal ───────────────────────────────────── */

const taskModal     = document.getElementById("new-task-modal");
const taskForm      = document.getElementById("new-task-form");

document.getElementById("new-task-btn").addEventListener("click", () => taskModal.classList.remove("hidden"));
document.getElementById("close-task-modal").addEventListener("click", closeTaskModal);
document.getElementById("cancel-task-modal").addEventListener("click", closeTaskModal);
taskModal.addEventListener("click", e => { if (e.target === taskModal) closeTaskModal(); });

function closeTaskModal() {
  taskModal.classList.add("hidden");
  taskForm.reset();
  document.getElementById("task-form-error").classList.add("hidden");
}

taskForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const errEl  = document.getElementById("task-form-error");
  errEl.classList.add("hidden");

  const btn     = taskForm.querySelector("button[type=submit]");
  const text    = btn.querySelector(".btn-text");
  const spinner = btn.querySelector(".btn-spinner");
  btn.disabled  = true;
  text.classList.add("hidden");
  spinner.classList.remove("hidden");

  try {
    const newTask = await api.post("/tasks/", {
      title:       document.getElementById("task-title").value.trim(),
      description: document.getElementById("task-desc").value.trim(),
      priority:    document.getElementById("task-priority").value,
      status:      document.getElementById("task-status").value,
      project_id:  Number(projectId),
    });

    tasks.push(newTask);
    renderBoard();
    closeTaskModal();
  } catch (err) {
    errEl.textContent = err.message;
    errEl.classList.remove("hidden");
  } finally {
    btn.disabled = false;
    text.classList.remove("hidden");
    spinner.classList.add("hidden");
  }
});

/* ── Task detail modal ───────────────────────────────────── */

const detailModal = document.getElementById("task-detail-modal");

function openTaskDetail(taskId) {
  const task = tasks.find(t => t.id === taskId);
  if (!task) return;
  activeTaskId = taskId;

  document.getElementById("detail-key").textContent    = `${projectKey}-${task.id}`;
  document.getElementById("detail-title").textContent  = task.title;
  document.getElementById("detail-desc").textContent   = task.description || "No description.";
  document.getElementById("detail-status").value       = task.status;
  document.getElementById("detail-priority-select").value = task.priority || "MEDIUM";
  document.getElementById("detail-priority").className = `priority-badge priority-${task.priority || "MEDIUM"}`;
  document.getElementById("detail-priority").textContent = PRIORITY_LABELS[task.priority] || task.priority;
  document.getElementById("detail-reporter").textContent = task.reporter?.username || task.reporter_id || "—";
  document.getElementById("detail-assignee").textContent = task.assignee?.username || task.assignee_id || "Unassigned";
  document.getElementById("detail-created").textContent  = task.created_at
    ? new Date(task.created_at).toLocaleDateString()
    : "—";

  loadComments(taskId);

  detailModal.classList.remove("hidden");
}

document.getElementById("close-detail-modal").addEventListener("click", closeDetailModal);
detailModal.addEventListener("click", e => { if (e.target === detailModal) closeDetailModal(); });

function closeDetailModal() {
  detailModal.classList.add("hidden");
  activeTaskId = null;
}

/* Save changes */
document.getElementById("save-task-btn").addEventListener("click", async () => {
  if (!activeTaskId) return;

  const status   = document.getElementById("detail-status").value;
  const priority = document.getElementById("detail-priority-select").value;

  try {
    const updated = await api.patch(`/tasks/${activeTaskId}/`, { status, priority });

    // Update local store
    const idx = tasks.findIndex(t => t.id === activeTaskId);
    if (idx !== -1) tasks[idx] = { ...tasks[idx], ...updated };

    renderBoard();
    closeDetailModal();
  } catch (err) {
    alert(`Failed to save: ${err.message}`);
  }
});

/* Delete task */
document.getElementById("delete-task-btn").addEventListener("click", async () => {
  if (!activeTaskId) return;
  if (!confirm("Delete this task? This cannot be undone.")) return;

  try {
    await api.delete(`/tasks/${activeTaskId}/`);
    tasks = tasks.filter(t => t.id !== activeTaskId);
    renderBoard();
    closeDetailModal();
  } catch (err) {
    alert(`Failed to delete: ${err.message}`);
  }
});

/* ── Comments ────────────────────────────────────────────── */

async function loadComments(taskId) {
  const listEl = document.getElementById("comments-list");
  listEl.innerHTML = '<div class="no-comments">Loading…</div>';

  try {
    const data = await api.get(`/tasks/${taskId}/comments/`);
    const comments = Array.isArray(data) ? data : (data.results || []);

    if (comments.length === 0) {
      listEl.innerHTML = '<div class="no-comments">No comments yet.</div>';
      return;
    }

    listEl.innerHTML = comments.map(c => {
      const author = c.author?.username || c.author_id || "Unknown";
      const date   = c.created_at ? new Date(c.created_at).toLocaleDateString() : "";
      return `
        <div class="comment-item">
          <div class="comment-avatar">${author[0].toUpperCase()}</div>
          <div class="comment-body">
            <span class="comment-author">${escHtml(author)}</span>
            <span class="comment-time">${escHtml(date)}</span>
            <div class="comment-text">${escHtml(c.content)}</div>
          </div>
        </div>`;
    }).join("");
  } catch {
    listEl.innerHTML = '<div class="no-comments">Could not load comments.</div>';
  }
}

document.getElementById("add-comment-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!activeTaskId) return;

  const input   = document.getElementById("comment-input");
  const content = input.value.trim();
  if (!content) return;

  try {
    await api.post(`/tasks/${activeTaskId}/comments/`, { content });
    input.value = "";
    loadComments(activeTaskId);
  } catch (err) {
    alert(`Failed to add comment: ${err.message}`);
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
loadBoard();
