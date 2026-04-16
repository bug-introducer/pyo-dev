/**
 * api.js — Thin wrapper around fetch() that:
 *   - Prepends API_BASE_URL to every path
 *   - Attaches the JWT token from localStorage as a Bearer header
 *   - Parses JSON responses
 *   - Throws an Error with the server's message on non-2xx responses
 */

const TOKEN_KEY = "taskflow_token";
const USER_KEY  = "taskflow_user";

/** Save the token received after login */
function saveAuth(token, user) {
  localStorage.setItem(TOKEN_KEY, token);
  localStorage.setItem(USER_KEY, JSON.stringify(user));
}

/** Clear auth data on logout */
function clearAuth() {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USER_KEY);
}

/** Returns the stored JWT token, or null */
function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

/** Returns the stored user object, or null */
function getCurrentUser() {
  const raw = localStorage.getItem(USER_KEY);
  return raw ? JSON.parse(raw) : null;
}

/** Redirect to login if not authenticated */
function requireAuth() {
  if (!getToken()) {
    window.location.href = "index.html";
  }
}

/**
 * Core request function.
 * @param {string} path        - e.g. "/auth/login"
 * @param {object} [options]   - fetch options (method, body, etc.)
 * @returns {Promise<any>}     - parsed JSON body
 */
async function apiRequest(path, options = {}) {
  const token = getToken();

  const headers = {
    "Content-Type": "application/json",
    ...(token ? { "Authorization": `Bearer ${token}` } : {}),
    ...(options.headers || {}),
  };

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers,
  });

  // 204 No Content — nothing to parse
  if (response.status === 204) return null;

  let data;
  try {
    data = await response.json();
  } catch {
    data = null;
  }

  if (!response.ok) {
    const message =
      (data && (data.message || data.error || data.detail)) ||
      `Request failed with status ${response.status}`;
    const err = new Error(message);
    err.status = response.status;
    err.data = data;
    throw err;
  }

  return data;
}

/* Convenience helpers */
const api = {
  get:    (path)         => apiRequest(path, { method: "GET" }),
  post:   (path, body)   => apiRequest(path, { method: "POST",   body: JSON.stringify(body) }),
  put:    (path, body)   => apiRequest(path, { method: "PUT",    body: JSON.stringify(body) }),
  patch:  (path, body)   => apiRequest(path, { method: "PATCH",  body: JSON.stringify(body) }),
  delete: (path)         => apiRequest(path, { method: "DELETE" }),
};
