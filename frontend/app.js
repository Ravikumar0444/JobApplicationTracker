// Change this if your FastAPI server runs on a different address.
const API_BASE = "http://127.0.0.1:8000";
const TOKEN_KEY = "careertrack_access_token";
let applications = [];
let editingId = null;
let toastTimer;

const $ = (id) => document.getElementById(id);
const token = () => localStorage.getItem(TOKEN_KEY);

function showToast(message, isError = false) {
  const el = $("toast");
  el.textContent = message;
  el.className = `toast show${isError ? " error" : ""}`;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.className = "toast", 3200);
}

async function api(path, options = {}) {
  const headers = { ...(options.headers || {}) };
  if (token()) headers.Authorization = `Bearer ${token()}`;
  if (options.body && !(options.body instanceof URLSearchParams)) {
    headers["Content-Type"] = "application/json";
  }
  const response = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (response.status === 204) return null;
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    if (response.status === 401) logout(false);
    const detail = data.detail;
    throw new Error(Array.isArray(detail) ? detail.map(x => x.msg).join(", ") : (detail || `Request failed (${response.status})`));
  }
  return data;
}

function switchAuth(mode) {
  document.querySelectorAll(".tab").forEach(tab => tab.classList.toggle("active", tab.dataset.auth === mode));
  $("loginForm").classList.toggle("hidden", mode !== "login");
  $("registerForm").classList.toggle("hidden", mode !== "register");
}

document.querySelectorAll(".tab").forEach(tab => tab.addEventListener("click", () => switchAuth(tab.dataset.auth)));

$("loginForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const loginForm = event.currentTarget;
  const form = new FormData(event.currentTarget);
  // FastAPI OAuth2PasswordRequestForm expects form-encoded username/password, not JSON.
  const body = new URLSearchParams({ username: form.get("username"), password: form.get("password") });
  try {
    const result = await api("/auth/login", { method: "POST", body });
    localStorage.setItem(TOKEN_KEY, result.access_token);
    await openApp();
    loginForm.reset();
    showToast("Welcome back!");
  } catch (error) { showToast(error.message, true); }
});


$("registerForm").addEventListener("submit", async (event) => {
  event.preventDefault();

  // Store the form before using await
  const registerForm = event.currentTarget;

  const form = new FormData(registerForm);
  const payload = Object.fromEntries(form.entries());

  try {
    // Step 1: Create user
    await api("/auth/register", {
      method: "POST",
      body: JSON.stringify(payload)
    });

    // Step 2: Automatically log in
    const loginBody = new URLSearchParams({
      username: payload.username,
      password: payload.password
    });

    const result = await api("/auth/login", {
      method: "POST",
      body: loginBody
    });

    // Step 3: Save JWT token
    localStorage.setItem(TOKEN_KEY, result.access_token);

    // Step 4: Reset registration form
    registerForm.reset();

    // Step 5: Open dashboard
    await openApp();

    // Step 6: Show success message
    showToast("Account created successfully! Welcome to CareerTrack.");

  } catch (error) {
    showToast(error.message, true);
  }
});

async function openApp() {
  try {
    const profile = await api("/applications/my-profile");
    $("authView").classList.add("hidden");
    $("appView").classList.remove("hidden");
    $("sideUsername").textContent = profile.username;
    $("avatar").textContent = (profile.username || "U").charAt(0).toUpperCase();
    $("welcomeTitle").textContent = `Good to see you, ${profile.username}.`;
    $("todayLabel").textContent = new Intl.DateTimeFormat("en-IN", { dateStyle: "medium" }).format(new Date());
    await loadApplications();
  } catch (error) {
    localStorage.removeItem(TOKEN_KEY);
    $("appView").classList.add("hidden");
    $("authView").classList.remove("hidden");
    if (error.message !== "Failed to fetch") showToast(error.message, true);
  }
}

function logout(showMessage = true) {
  localStorage.removeItem(TOKEN_KEY);
  applications = [];
  $("appView").classList.add("hidden");
  $("authView").classList.remove("hidden");
  switchAuth("login");
  if (showMessage) showToast("You have signed out.");
}

$("logoutBtn").addEventListener("click", () => logout());

async function loadApplications() {
  try {
    applications = await api("/applications/");
    renderDashboard();
    renderApplications();
  } catch (error) { showToast(error.message, true); }
}

function statusClass(status) {
  return `status-${String(status || "")
    .toLowerCase()
    .replace(/\s+/g, "-")}`;
}
function dateLabel(value) {
  if (!value) return "—";
  const date = new Date(`${value}T00:00:00`);
  return Number.isNaN(date.getTime()) ? value : new Intl.DateTimeFormat("en-IN", { day: "2-digit", month: "short", year: "numeric" }).format(date);
}
function emptyState(message = "No applications yet") {
  return `<div class="empty-state"><strong>${message}</strong>Add your first application to start tracking your progress.</div>`;
}
function tableMarkup(items, showActions = false) {
  if (!items.length) return emptyState();
  const rows = items.map(app => `
    <tr>
      <td><div class="company-cell"><strong>${escapeHtml(app.company_name)}</strong><small>${escapeHtml(app.job_role)}</small></div></td>
      <td>${dateLabel(app.application_date)}</td>
      <td><span class="status ${statusClass(app.status)}">${escapeHtml(app.status)}</span></td>
      ${showActions ? `<td><div class="row-actions"><button class="small-btn" data-edit="${app.id}">Edit</button><button class="small-btn" data-delete="${app.id}">Delete</button></div></td>` : ""}
    </tr>`).join("");
  return `<table><thead><tr><th>Company / role</th><th>Applied on</th><th>Status</th>${showActions ? "<th>Actions</th>" : ""}</tr></thead><tbody>${rows}</tbody></table>`;
}
function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
}
function renderDashboard() {
  $("totalStat").textContent = applications.length;
  $("interviewStat").textContent = applications.filter(a => a.status === "Interview").length;
  $("offerStat").textContent = applications.filter(a => a.status === "Offer").length;
  $("rejectedStat").textContent = applications.filter(a => a.status === "Rejected").length;
  const recent = [...applications].sort((a,b) => b.application_date.localeCompare(a.application_date)).slice(0,5);
  $("recentList").innerHTML = tableMarkup(recent);
}
function renderApplications() {
  const search = $("searchInput").value.trim().toLowerCase();
  const status = $("statusFilter").value;
  const direction = $("sortOrder").value;
  const filtered = applications.filter(app => {
    const matchesSearch = `${app.company_name} ${app.job_role}`.toLowerCase().includes(search);
    return matchesSearch && (!status || app.status === status);
  }).sort((a,b) => direction === "asc" ? a.application_date.localeCompare(b.application_date) : b.application_date.localeCompare(a.application_date));
  $("allList").innerHTML = tableMarkup(filtered, true);
}
["searchInput", "statusFilter", "sortOrder"].forEach(id => $(id).addEventListener("input", renderApplications));

function showSection(section) {
  const dashboard = section === "dashboard";
  $("dashboardSection").classList.toggle("hidden", !dashboard);
  $("applicationsSection").classList.toggle("hidden", dashboard);
  $("pageTitle").textContent = dashboard ? "Overview" : "Applications";
  $("dashboardNav").classList.toggle("active", dashboard);
  $("applicationsNav").classList.toggle("active", !dashboard);
}
$("dashboardNav").addEventListener("click", () => showSection("dashboard"));
$("applicationsNav").addEventListener("click", () => showSection("applications"));
$("viewAllBtn").addEventListener("click", () => showSection("applications"));

function openModal(app = null) {
  editingId = app ? app.id : null;
  $("modalTitle").textContent = app ? "Edit application" : "Add application";
  const form = $("applicationForm");
  form.reset();
  form.elements.company_name.value = app?.company_name || "";
  form.elements.job_role.value = app?.job_role || "";
  form.elements.application_date.value = app?.application_date || new Date().toISOString().slice(0,10);
  form.elements.status.value = app?.status || "Applied";
  $("saveApplicationBtn").textContent = app ? "Update application" : "Save application";
  $("applicationModal").classList.remove("hidden");
}
function closeModal() { $("applicationModal").classList.add("hidden"); }
["addTopBtn", "addListBtn"].forEach(id => $(id).addEventListener("click", () => openModal()));
["closeModal", "cancelModal"].forEach(id => $(id).addEventListener("click", closeModal));
$("applicationModal").addEventListener("click", event => { if (event.target === $("applicationModal")) closeModal(); });

$("applicationForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(event.currentTarget).entries());
  try {
    if (editingId) {
      await api(`/applications/application/${editingId}`, { method: "PUT", body: JSON.stringify(payload) });
      showToast("Application updated.");
    } else {
      await api("/applications/application", { method: "POST", body: JSON.stringify(payload) });
      showToast("Application added.");
    }
    closeModal();
    await loadApplications();
  } catch (error) { showToast(error.message, true); }
});

document.addEventListener("click", async (event) => {
  const editButton = event.target.closest("[data-edit]");
  const deleteButton = event.target.closest("[data-delete]");
  if (editButton) {
    const app = applications.find(item => item.id === Number(editButton.dataset.edit));
    if (app) openModal(app);
  }
  if (deleteButton) {
    const id = Number(deleteButton.dataset.delete);
    const app = applications.find(item => item.id === id);
    if (!app || !confirm(`Delete the application for ${app.company_name}?`)) return;
    try {
      await api(`/applications/application/${id}`, { method: "DELETE" });
      showToast("Application deleted.");
      await loadApplications();
    } catch (error) { showToast(error.message, true); }
  }
});

// Restore an existing session when the page is refreshed.
if (token()) openApp();
