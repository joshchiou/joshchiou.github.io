// Scripts every page runs, in one deferred file: it runs after jQuery, Bootstrap and theme.js, and
// before the page's own scripts (_includes/scripts.liquid). Page-specific code lives in
// assets/js/pages/, named in each page's front matter.

// add bootstrap classes to tables
$(document).ready(function () {
  $("table").each(function () {
    if (determineComputedTheme() == "dark") {
      $(this).addClass("table-dark");
    } else {
      $(this).removeClass("table-dark");
    }

    // only select tables that are not inside an element with "news" (about page) or "card" (cv page) class
    if (
      $(this).parents('[class*="news"]').length == 0 &&
      $(this).parents('[class*="card"]').length == 0 &&
      $(this).parents('[class*="archive"]').length == 0 &&
      $(this).parents("code").length == 0
    ) {
      // make table use bootstrap-table
      $(this).attr("data-toggle", "table");
      // add some classes to make the table look better
      // $(this).addClass('table-sm');
      $(this).addClass("table-hover");
    }
  });
});

// Scroll entrance animations. Kept outside the jQuery block so content still
// appears if jQuery fails to load; .animate-in elements are only hidden once
// html.anim-ready is set here (see _sass/_custom.scss).
(function () {
  if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  function init() {
    var animateEls = document.querySelectorAll(".animate-in");
    if (animateEls.length === 0) return;
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1 }
    );
    document.documentElement.classList.add("anim-ready");
    animateEls.forEach(function (el) {
      observer.observe(el);
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

// Altmetric badges: mark each donut image once it has loaded, so dark mode can put the white disc
// behind it only then (_sass/_custom.scss). Load events don't bubble, so listen in the capture phase.
document.addEventListener(
  "load",
  function (e) {
    var t = e.target;
    if (t && t.tagName === "IMG" && t.closest && t.closest(".altmetric-embed")) t.classList.add("is-loaded");
  },
  true
);
// Fallback for badges whose image finished loading before it was observed: never leave a loaded
// donut hidden.
window.addEventListener("load", function () {
  var markLoaded = function () {
    document.querySelectorAll(".altmetric-embed img:not(.is-loaded)").forEach(function (img) {
      if (img.complete && img.naturalWidth > 0) img.classList.add("is-loaded");
    });
  };
  markLoaded();
  setTimeout(markLoaded, 2000);
});

// "N more authors" on publication entries: a button that swaps the short and full author lists.
document.addEventListener("click", function (e) {
  var btn = e.target.closest && e.target.closest("button.more-authors");
  if (!btn) return;
  var expanded = btn.getAttribute("aria-expanded") === "true";
  btn.innerHTML = expanded ? btn.dataset.collapsed : btn.dataset.expanded;
  btn.setAttribute("aria-expanded", String(!expanded));
});

// CV: "Show all N skills" reveals the chips past the first four of each area.
document.addEventListener("click", function (e) {
  var btn = e.target.closest && e.target.closest(".skill-chips-toggle");
  if (!btn) return;
  var box = document.getElementById("skill-chips");
  var open = box.classList.toggle("is-expanded");
  btn.setAttribute("aria-expanded", String(open));
  btn.textContent = open ? "Show fewer" : "Show all " + btn.dataset.total + " skills";
});

// Abstract, award and cite toggles are links without an href: make Enter and Space work, and
// report whether the panel is open.
document.addEventListener("keydown", function (e) {
  if (e.key !== "Enter" && e.key !== " ") return;
  var el = e.target.closest && e.target.closest('.publications a[role="button"]:not([href])');
  if (!el) return;
  e.preventDefault();
  el.click();
});
document.addEventListener("click", function (e) {
  var el = e.target.closest && e.target.closest('.publications a[role="button"]:not([href])');
  if (!el) return;
  // Runs after the jQuery handlers below have toggled the panels.
  setTimeout(function () {
    var entry = el.parentElement.parentElement;
    entry.querySelectorAll('a[role="button"]:not([href])').forEach(function (a) {
      var kind = ["abstract", "award", "bibtex"].find(function (k) {
        return a.classList.contains(k);
      });
      var panel = kind && entry.querySelector("." + kind + ".hidden");
      a.setAttribute("aria-expanded", String(Boolean(panel && panel.classList.contains("open"))));
    });
  }, 0);
});

$(document).ready(function () {
  // add toggle functionality to abstract, award and bibtex buttons
  $("a.abstract").click(function () {
    $(this).parent().parent().find(".abstract.hidden").toggleClass("open");
    $(this).parent().parent().find(".award.hidden.open").toggleClass("open");
    $(this).parent().parent().find(".bibtex.hidden.open").toggleClass("open");
  });
  $("a.award").click(function () {
    $(this).parent().parent().find(".abstract.hidden.open").toggleClass("open");
    $(this).parent().parent().find(".award.hidden").toggleClass("open");
    $(this).parent().parent().find(".bibtex.hidden.open").toggleClass("open");
  });
  $("a.bibtex").click(function () {
    $(this).parent().parent().find(".abstract.hidden.open").toggleClass("open");
    $(this).parent().parent().find(".award.hidden.open").toggleClass("open");
    $(this).parent().parent().find(".bibtex.hidden").toggleClass("open");
  });
  $("a").removeClass("waves-effect waves-light");

  // bootstrap-toc
  if ($("#toc-sidebar").length) {
    // remove related publications years from the TOC
    $(".publications h2").each(function () {
      $(this).attr("data-toc-skip", "");
    });
    var navSelector = "#toc-sidebar";
    var $myNav = $(navSelector);
    Toc.init($myNav);
    $("body").scrollspy({
      target: navSelector,
    });
  }

  // trigger popovers
  $('[data-toggle="popover"]').popover({
    trigger: "hover",
  });
});

// Image zoom on pages that load medium-zoom (libs: [medium_zoom]). theme.js updates its background.
var medium_zoom;
$(document).ready(function () {
  if (typeof mediumZoom === "undefined") return;
  medium_zoom = mediumZoom("[data-zoomable]", {
    background: getComputedStyle(document.documentElement).getPropertyValue("--global-bg-color") + "ee", // + 'ee' for transparency.
  });
});

// Back-to-top button (assets/js/vanilla-back-to-top.min.js, loaded when back_to_top is on).
if (typeof addBackToTop === "function") addBackToTop();

// Scroll progress bar under the navbar (header.liquid renders it when enable_progressbar is on).
// Adapted from https://css-tricks.com/reading-position-indicator/ by Pankaj Parashar.
(function () {
  var progressBar = $("#progress");
  if (!progressBar.length) return;
  function getCurrentScrollPosition() {
    return $(window).scrollTop();
  }
  function getDistanceToScroll() {
    return $(document).height() - $(window).height();
  }
  function initializeProgressElement() {
    var navbarHeight = $("#navbar").outerHeight(true);
    $("body").css({ "padding-top": navbarHeight });
    $("progress-container").css({ "padding-top": navbarHeight });
    progressBar.css({ top: navbarHeight });
    progressBar.attr({ max: getDistanceToScroll(), value: getCurrentScrollPosition() });
  }
  // Wait a moment after load: images resized by CSS change the page height.
  window.addEventListener("load", function () {
    setTimeout(function () {
      initializeProgressElement();
      $(document).on("scroll", function () {
        progressBar.attr({ value: getCurrentScrollPosition() });
      });
      $(window).on("resize", initializeProgressElement);
    }, 50);
  });
})();

// Altmetric badges load as they near the viewport: a full publication list is 30-odd donut images
// and as many API calls. Each badge starts as .altmetric-lazy (same slot, see _publications.scss)
// and becomes .altmetric-embed, the class Altmetric's script looks for, when it is about to show.
(function () {
  var badges = document.querySelectorAll(".altmetric-lazy");
  if (!badges.length) return;
  var script = null;
  function show(el) {
    el.classList.replace("altmetric-lazy", "altmetric-embed");
    if (typeof window._altmetric_embed_init === "function") {
      window._altmetric_embed_init(el.parentElement);
    } else if (!script) {
      // The script fills every .altmetric-embed present when it runs.
      script = document.createElement("script");
      script.src = "https://d1bxh8uas1mnw7.cloudfront.net/assets/embed.js";
      script.async = true;
      document.head.appendChild(script);
    }
  }
  if (!("IntersectionObserver" in window)) {
    badges.forEach(show);
    return;
  }
  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        observer.unobserve(entry.target);
        show(entry.target);
      });
    },
    { rootMargin: "400px 0px" }
  );
  badges.forEach(function (el) {
    observer.observe(el);
  });
})();

// Altmetric's embed.js appends domain=<site> to the details.php URL, which Altmetric's server
// rejects; rewrite each badge link to the canonical details/<id> page, or to the DOI while the score
// is 0. embed.js sets href after inserting the link, so watch attribute changes too.
(function () {
  if (!document.querySelector(".altmetric-embed, .altmetric-lazy")) return;
  function fixAltmetricLinks() {
    document.querySelectorAll(".altmetric-embed a").forEach(function (a) {
      var href = a.getAttribute("href") || "";
      if (href.indexOf("details.php") === -1) return;
      var citationMatch = href.match(/citation_id=(\d+)/);
      if (citationMatch) {
        a.setAttribute("href", "https://www.altmetric.com/details/" + citationMatch[1]);
        return;
      }
      var doiMatch = href.match(/[?&]doi=([^&]+)/);
      if (doiMatch) {
        a.setAttribute("href", "https://doi.org/" + decodeURIComponent(doiMatch[1]));
      }
    });
  }
  new MutationObserver(function () {
    setTimeout(fixAltmetricLinks, 0);
  }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["href"] });
  fixAltmetricLinks();
  // Badges can arrive after window.load; check again for a few seconds.
  var polls = 0;
  var id = setInterval(function () {
    fixAltmetricLinks();
    if (++polls >= 10) clearInterval(id);
  }, 500);
})();

// Search key hint: the menu shows "ctrl k" (⌘ k on a Mac) on wide screens and "search" in the phone
// menu (header.liquid).
(function () {
  var key = document.querySelector("#search-toggle .search-key");
  if (key && navigator.platform.toUpperCase().indexOf("MAC") >= 0) key.textContent = "\u2318 k";
})();

// Ctrl+K search palette. Its 34 module files (assets/js/search/) and the index (search-data.js)
// load the first time someone opens it, from the menu button or the shortcut. After that the
// palette's own hotkeys take over. Closing it returns focus to whatever opened it.
(function () {
  var ninja = document.querySelector("ninja-keys");
  if (!ninja) return;
  if (document.documentElement.getAttribute("data-theme") === "dark") ninja.classList.add("dark");
  var loading = null;
  var ready = false;
  var opener = null;

  function loadIndex() {
    return new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = ninja.dataset.index;
      s.onload = resolve;
      s.onerror = reject;
      document.head.appendChild(s);
    });
  }

  function returnFocus() {
    var el = opener;
    opener = null;
    // In the phone menu the search button is hidden once the menu collapses; use the menu button.
    if (el && el.offsetParent === null) el = document.querySelector(".navbar-toggler");
    if (el && el.focus) el.focus();
  }

  function load() {
    if (!loading) {
      loading = Promise.all([import(ninja.dataset.module), loadIndex()])
        .then(function () {
          return customElements.whenDefined("ninja-keys");
        })
        .then(function () {
          ninja.data = window.searchIndex;
          var open = ninja.open.bind(ninja);
          var close = ninja.close.bind(ninja);
          ninja.open = function (options) {
            if (!ninja.visible) opener = document.activeElement;
            open(options);
          };
          ninja.close = function () {
            close();
            returnFocus();
          };
          return ninja.updateComplete;
        })
        .then(function () {
          ready = true;
        });
    }
    return loading;
  }

  window.openSearchModal = function () {
    var from = document.activeElement;
    var nav = $("#navbarNav");
    if (nav.hasClass("show")) nav.collapse("hide");
    load().then(function () {
      ninja.open();
      opener = from;
    });
  };

  var toggle = document.getElementById("search-toggle");
  if (toggle) toggle.addEventListener("click", window.openSearchModal);

  document.addEventListener("keydown", function (e) {
    if (ready || !(e.ctrlKey || e.metaKey) || e.key.toLowerCase() !== "k") return;
    var t = e.target;
    if (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) return;
    e.preventDefault();
    window.openSearchModal();
  });
})();
