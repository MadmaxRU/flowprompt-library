const state = { prompts: [], category: "All", query: "" };

const grid = document.querySelector("#prompt-grid");
const filters = document.querySelector("#filters");
const search = document.querySelector("#prompt-search");
const count = document.querySelector("#result-count");
const empty = document.querySelector("#empty-state");
const toast = document.querySelector("#toast");

const escapeHtml = (value) => String(value)
  .replaceAll("&", "&amp;")
  .replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;")
  .replaceAll('"', "&quot;")
  .replaceAll("'", "&#039;");

function showToast(message = "Prompt copied") {
  toast.textContent = message;
  toast.classList.add("is-visible");
  window.clearTimeout(showToast.timer);
  showToast.timer = window.setTimeout(() => toast.classList.remove("is-visible"), 1800);
}

async function copyPrompt(prompt) {
  await navigator.clipboard.writeText(prompt);
  showToast();
}

function renderFilters() {
  const categories = ["All", ...new Set(state.prompts.map((item) => item.category))];
  filters.innerHTML = categories.map((category) => `
    <button class="filter-button" type="button" data-category="${escapeHtml(category)}" aria-pressed="${category === state.category}">
      ${escapeHtml(category)}
    </button>
  `).join("");
  filters.querySelectorAll("button").forEach((button) => {
    button.addEventListener("click", () => {
      state.category = button.dataset.category;
      renderFilters();
      renderCards();
    });
  });
}

function filteredPrompts() {
  const needle = state.query.trim().toLowerCase();
  return state.prompts.filter((item) => {
    const categoryMatch = state.category === "All" || item.category === state.category;
    const searchable = [item.title, item.summary, item.category, ...item.tools, ...item.tags].join(" ").toLowerCase();
    return categoryMatch && (!needle || searchable.includes(needle));
  });
}

function renderCards() {
  const items = filteredPrompts();
  count.textContent = `${items.length} ${items.length === 1 ? "system" : "systems"}`;
  empty.hidden = items.length > 0;
  grid.innerHTML = items.map((item) => `
    <article class="prompt-card">
      <div class="card-top">
        <span class="category-label">${escapeHtml(item.category)}</span>
        <span class="difficulty">${escapeHtml(item.level)}</span>
      </div>
      <h3>${escapeHtml(item.title)}</h3>
      <p>${escapeHtml(item.summary)}</p>
      <div class="tool-list">${item.tools.slice(0, 4).map((tool) => `<span>${escapeHtml(tool)}</span>`).join("")}</div>
      <div class="card-actions">
        <a class="card-link" href="prompts/${encodeURIComponent(item.slug)}/">
          Open system <i data-lucide="arrow-up-right" aria-hidden="true"></i>
        </a>
        <button class="copy-button" type="button" data-copy="${escapeHtml(item.slug)}" title="Copy prompt" aria-label="Copy ${escapeHtml(item.title)}">
          <i data-lucide="copy" aria-hidden="true"></i>
        </button>
      </div>
    </article>
  `).join("");

  grid.querySelectorAll("[data-copy]").forEach((button) => {
    const item = state.prompts.find((prompt) => prompt.slug === button.dataset.copy);
    button.addEventListener("click", () => copyPrompt(item.prompt));
  });
  if (window.lucide) window.lucide.createIcons();
}

async function init() {
  try {
    const response = await fetch("data/prompts.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    state.prompts = await response.json();
    renderFilters();
    renderCards();
  } catch (error) {
    count.textContent = "Library unavailable";
    empty.hidden = false;
    empty.querySelector("h3").textContent = "Could not load the library";
    empty.querySelector("p").textContent = "Refresh the page or try again shortly.";
  }
}

search.addEventListener("input", (event) => {
  state.query = event.target.value;
  renderCards();
});

document.addEventListener("DOMContentLoaded", init);

