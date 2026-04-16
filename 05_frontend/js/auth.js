/**
 * auth.js — Login and Register page logic
 */

// If already logged in, go straight to dashboard
if (getToken()) {
  window.location.href = "dashboard.html";
}

/* ── Tab switching ────────────────────────────────────────── */

const tabs        = document.querySelectorAll(".auth-tab");
const loginForm   = document.getElementById("login-form");
const registerForm= document.getElementById("register-form");

tabs.forEach(tab => {
  tab.addEventListener("click", () => {
    tabs.forEach(t => t.classList.remove("active"));
    tab.classList.add("active");

    const target = tab.dataset.tab;
    loginForm.classList.toggle("hidden", target !== "login");
    registerForm.classList.toggle("hidden", target !== "register");

    // Clear errors when switching
    setError("login-error", "");
    setError("register-error", "");
    document.getElementById("register-success").classList.add("hidden");
  });
});

/* ── Helpers ──────────────────────────────────────────────── */

function setError(id, message) {
  const el = document.getElementById(id);
  el.textContent = message;
  el.classList.toggle("hidden", !message);
}

function setLoading(form, loading) {
  const btn     = form.querySelector("button[type=submit]");
  const text    = btn.querySelector(".btn-text");
  const spinner = btn.querySelector(".btn-spinner");
  btn.disabled  = loading;
  text.classList.toggle("hidden", loading);
  spinner.classList.toggle("hidden", !loading);
}

/* ── Login ────────────────────────────────────────────────── */

loginForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  setError("login-error", "");
  setLoading(loginForm, true);

  const username = document.getElementById("login-username").value.trim();
  const password = document.getElementById("login-password").value;

  try {
    const data = await api.post("/auth/login", { username, password });

    // Both Flask (access_token) and Django (access) are handled
    const token = data.access_token || data.access;
    if (!token) throw new Error("No token returned from server.");

    // Store token and a minimal user object
    saveAuth(token, { username });

    window.location.href = "dashboard.html";
  } catch (err) {
    setError("login-error", err.message);
    setLoading(loginForm, false);
  }
});

/* ── Register ─────────────────────────────────────────────── */

registerForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  setError("register-error", "");
  document.getElementById("register-success").classList.add("hidden");
  setLoading(registerForm, true);

  const username = document.getElementById("reg-username").value.trim();
  const email    = document.getElementById("reg-email").value.trim();
  const password = document.getElementById("reg-password").value;

  try {
    await api.post("/auth/register", { username, email, password });

    // Show success and switch to login tab
    const successEl = document.getElementById("register-success");
    successEl.textContent = "Account created! You can now log in.";
    successEl.classList.remove("hidden");
    registerForm.reset();

    // Auto-switch to login tab after 1.5s
    setTimeout(() => {
      document.querySelector('[data-tab="login"]').click();
      document.getElementById("login-username").value = username;
    }, 1500);
  } catch (err) {
    setError("register-error", err.message);
  } finally {
    setLoading(registerForm, false);
  }
});
