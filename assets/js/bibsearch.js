import { highlightSearchTerm } from "./highlight-search-term.js";

// Publications page: text search (kept in the URL hash, as in upstream al-folio, unless the
// hash is the id of an entry or heading, which is then a plain link)
// plus two dropdowns, "show" (selected papers, or first or co-first authorship)
// and "theme", kept in the query string (e.g. ?show=first&theme=diabetes). A journal filter
// (?journal=Nature) has no dropdown: the homepage journal chips link to it.
// While anything is filtered, a talk or press item stays only if a paper named in its
// data-papers is still listed, or if the search term (used alone) is in its own text.
// Each entry carries its filter data on a hidden .pub-filter-data span from
// _layouts/bib.liquid.
document.addEventListener("DOMContentLoaded", function () {
  const searchInput = document.getElementById("bibsearch");
  if (!searchInput) return;
  const clearBtn = document.getElementById("bibsearch-clear");
  const countEl = document.getElementById("bibsearch-count");
  const resetBtn = document.getElementById("pub-filter-reset");
  const emptyEl = document.getElementById("pub-filter-empty");
  const selects = {
    show: document.getElementById("pub-filter-show"),
    theme: document.getElementById("pub-filter-theme"),
  };

  const items = Array.from(document.querySelectorAll(".publications ol.bibliography > li"));
  const dataOf = (li) => {
    const d = li.querySelector(".pub-filter-data");
    return d ? d.dataset : {};
  };
  const related = Array.from(document.querySelectorAll(".publications .talk-item"));
  const isCounted = (li) => dataOf(li).counted !== "false";
  const countedTotal = items.filter(isCounted).length;

  // Start from the query string, ignoring values the dropdowns don't offer.
  const state = { show: "", theme: "", journal: "" };
  const params = new URLSearchParams(window.location.search);
  Object.entries(selects).forEach(([key, el]) => {
    const value = params.get(key);
    if (value && Array.from(el.options, (o) => o.value).includes(value)) state[key] = value;
  });
  const journals = new Set(items.map((li) => dataOf(li).journal).filter(Boolean));
  if (journals.has(params.get("journal"))) state.journal = params.get("journal");

  const matchesFilters = (li) => {
    const d = dataOf(li);
    if (state.show === "selected" && d.selected !== "true") return false;
    if (state.show === "first" && d.role !== "first") return false;
    if (state.journal && d.journal !== state.journal) return false;
    if (state.theme) {
      const themes = (d.themes || "").split(/\s+/).filter(Boolean);
      if (state.theme === "other" ? themes.length > 0 : !themes.includes(state.theme)) return false;
    }
    return true;
  };

  const syncControls = () => {
    Object.entries(selects).forEach(([key, el]) => {
      el.value = state[key];
      el.classList.toggle("active", Boolean(state[key]));
    });
  };

  const syncUrl = () => {
    const q = new URLSearchParams();
    Object.entries(state).forEach(([k, v]) => v && q.set(k, v));
    const qs = q.toString();
    const url = window.location.pathname + (qs ? "?" + qs : "") + window.location.hash;
    window.history.replaceState(null, "", url);
  };

  const apply = () => {
    const searchTerm = searchInput.value.toLowerCase().trim();
    document.querySelectorAll(".publications .unloaded").forEach((el) => el.classList.remove("unloaded"));

    // Text matches (highlightSearchTerm also paints the matches).
    let textMisses = new Set();
    const nonMatching = highlightSearchTerm({ search: searchTerm, selector: ".publications ol.bibliography > li" });
    if (nonMatching) {
      textMisses = new Set(nonMatching);
    } else if (searchTerm && !CSS.highlights) {
      items.forEach((li) => li.innerText.toLowerCase().includes(searchTerm) || textMisses.add(li));
    }
    // The visible text shows a short author list and no abstract: also match the full author
    // list, journal and summary carried on each entry, and its collapsed abstract.
    if (searchTerm) {
      textMisses.forEach((li) => {
        const abstract = li.querySelector(".abstract.hidden");
        const extra = (dataOf(li).search || "") + " " + (abstract ? abstract.textContent : "");
        if (extra.toLowerCase().includes(searchTerm)) textMisses.delete(li);
      });
    }

    // The count matches the page header: entries with counted = {false} in papers.bib (the
    // thesis) are listed but not counted (D-019).
    let visible = 0;
    let uncountedVisible = 0;
    items.forEach((li) => {
      if (textMisses.has(li) || !matchesFilters(li)) li.classList.add("unloaded");
      else if (isCounted(li)) visible += 1;
      else uncountedVisible += 1;
    });

    // Hide a year heading and its list when nothing in it is left.
    document.querySelectorAll(".publications ol.bibliography").forEach((ol) => {
      if (!ol.querySelector(":scope > li:not(.unloaded)")) {
        ol.classList.add("unloaded");
        const heading = ol.previousElementSibling;
        if (heading && /^H[2-4]$/.test(heading.tagName)) heading.classList.add("unloaded");
      }
    });

    const narrowed = Boolean(state.show || state.theme || state.journal);
    const filtering = Boolean(searchTerm || narrowed);
    const listed = (key) => {
      const entry = document.getElementById(key);
      const li = entry && entry.closest("ol.bibliography > li");
      return Boolean(li) && !li.classList.contains("unloaded");
    };
    related.forEach((li) => {
      const keys = (li.dataset.papers || "").split(/\s+/).filter(Boolean);
      const ownText = Boolean(searchTerm) && !narrowed && li.textContent.toLowerCase().includes(searchTerm);
      if (filtering && !keys.some(listed) && !ownText) li.classList.add("unloaded");
    });
    document.querySelectorAll(".publications .talks-list").forEach((ul) => {
      if (ul.querySelector(":scope > .talk-item:not(.unloaded)")) return;
      ul.classList.add("unloaded");
      if (ul.previousElementSibling) ul.previousElementSibling.classList.add("unloaded");
    });

    if (countEl) {
      // The element stays in the page (empty when idle) so screen readers announce the first change.
      const extra = uncountedVisible ? `, plus the PhD thesis` : "";
      const where = state.journal ? ` in ${state.journal}` : "";
      countEl.textContent = filtering ? `Showing ${visible} of ${countedTotal} publications${where}${extra}` : "";
    }
    if (resetBtn) resetBtn.hidden = !filtering;
    if (emptyEl) emptyEl.hidden = !(filtering && visible + uncountedVisible === 0);
    if (clearBtn) clearBtn.hidden = !searchTerm;
  };

  const setFilter = (key, value) => {
    state[key] = value;
    syncControls();
    syncUrl();
    apply();
  };

  Object.entries(selects).forEach(([key, el]) => el.addEventListener("change", () => setFilter(key, el.value)));

  // Filter on every keystroke, at most once per frame (40 entries is cheap). The old 300 ms
  // debounce made the first keystroke look ignored.
  let frame = 0;
  searchInput.addEventListener("input", function () {
    if (frame) return;
    frame = requestAnimationFrame(() => {
      frame = 0;
      apply();
    });
  });

  const clearSearch = () => {
    searchInput.value = "";
    if (window.location.hash) {
      window.history.replaceState(null, "", window.location.pathname + window.location.search);
    }
  };

  if (clearBtn) {
    clearBtn.addEventListener("click", function () {
      clearSearch();
      apply();
      searchInput.focus();
    });
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      clearSearch();
      state.show = state.theme = state.journal = "";
      syncControls();
      syncUrl();
      apply();
      searchInput.focus();
    });
  }

  searchInput.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      clearSearch();
      apply();
      searchInput.blur();
    }
  });

  // A #term in the URL fills the box. Without one, keep whatever the visitor already typed
  // before this module loaded instead of clearing it.
  const readHash = () => {
    const term = decodeURIComponent(window.location.hash.substring(1));
    // The search palette links to /publications/#<bib key>, and #talks and #press are headings.
    const target = term ? document.getElementById(term) : null;
    if (target) {
      searchInput.value = "";
      apply();
      target.scrollIntoView();
      return;
    }
    if (term || window.location.hash) searchInput.value = term;
    apply();
  };
  window.addEventListener("hashchange", readHash);

  syncControls();
  readHash();
});
