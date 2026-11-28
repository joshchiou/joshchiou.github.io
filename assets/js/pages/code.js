// Contribution filters by type and language (_pages/code.md).
(function () {
  var activeType = "";
  var activeLang = "";

  function applyFilters() {
    var filtered = activeType !== "" || activeLang !== "";
    var items = document.querySelectorAll("#contrib-list .contribution-item");
    var headers = document.querySelectorAll("#contrib-list .contrib-year-header");
    var anyVisible = false;

    items.forEach(function (item) {
      var typeMatch = !activeType || item.getAttribute("data-type") === activeType;
      var langMatch = !activeLang || item.getAttribute("data-lang") === activeLang;
      var visible = typeMatch && langMatch;
      item.style.display = visible ? "" : "none";
      if (visible) anyVisible = true;
    });

    // Hide year headers when all their items are hidden
    headers.forEach(function (header) {
      var next = header.nextElementSibling;
      var hasVisible = false;
      while (next && !next.classList.contains("contrib-year-header")) {
        if (next.style.display !== "none") {
          hasVisible = true;
          break;
        }
        next = next.nextElementSibling;
      }
      header.style.display = hasVisible ? "" : "none";
    });

    var empty = document.getElementById("contrib-empty");
    if (empty) empty.style.display = anyVisible ? "none" : "";
  }

  document.querySelectorAll(".contrib-filter-btn[data-filter-type]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll(".contrib-filter-btn[data-filter-type]").forEach(function (b) {
        b.classList.remove("active");
        b.setAttribute("aria-pressed", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-pressed", "true");
      activeType = btn.getAttribute("data-filter-type");
      applyFilters();
    });
  });

  document.querySelectorAll(".contrib-filter-btn[data-filter-lang]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll(".contrib-filter-btn[data-filter-lang]").forEach(function (b) {
        b.classList.remove("active");
        b.setAttribute("aria-pressed", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-pressed", "true");
      activeLang = btn.getAttribute("data-filter-lang");
      applyFilters();
    });
  });

  // Apply on load to show only featured items initially
  applyFilters();
})();
