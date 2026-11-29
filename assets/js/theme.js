// Deferred. The inline snippet in head.liquid sets data-theme before first paint (D-016).

// Toggle through light, dark, and system theme settings.
let toggleThemeSetting = () => {
  let themeSetting = determineThemeSetting();
  if (themeSetting == "system") {
    setThemeSetting("light");
  } else if (themeSetting == "light") {
    setThemeSetting("dark");
  } else {
    setThemeSetting("system");
  }
};

// Change the theme setting and apply the theme.
let setThemeSetting = (themeSetting) => {
  localStorage.setItem("theme", themeSetting);

  document.documentElement.setAttribute("data-theme-setting", themeSetting);

  applyTheme();
};

// Apply the computed dark or light theme to the website.
let applyTheme = () => {
  let theme = determineComputedTheme();

  transTheme();
  setHighlight(theme);
  setSearchTheme(theme);

  document.documentElement.setAttribute("data-theme", theme);
  labelThemeToggle(theme);

  // Add class to tables.
  let tables = document.getElementsByTagName("table");
  for (let i = 0; i < tables.length; i++) {
    if (theme == "dark") {
      tables[i].classList.add("table-dark");
    } else {
      tables[i].classList.remove("table-dark");
    }
  }

  // Updates the background of medium-zoom overlay.
  if (typeof medium_zoom !== "undefined") {
    medium_zoom.update({
      background: getComputedStyle(document.documentElement).getPropertyValue("--global-bg-color") + "ee", // + 'ee' for trasparency.
    });
  }
};

let setHighlight = (theme) => {
  // The code-highlighting stylesheets are only on pages with code blocks (head.liquid).
  if (!document.getElementById("highlight_theme_light")) return;
  if (theme == "dark") {
    document.getElementById("highlight_theme_light").media = "none";
    document.getElementById("highlight_theme_dark").media = "";
  } else {
    document.getElementById("highlight_theme_dark").media = "none";
    document.getElementById("highlight_theme_light").media = "";
  }
};

let setSearchTheme = (theme) => {
  const ninjaKeys = document.querySelector("ninja-keys");
  if (!ninjaKeys) return;

  if (theme === "dark") {
    ninjaKeys.classList.add("dark");
  } else {
    ninjaKeys.classList.remove("dark");
  }
};

// Switch themes instantly. Upstream al-folio faded every property over 750 ms (html.transition),
// which passed through low-contrast mid-grays and, because it also ran on page load, faded the
// /news/ table text in from dark gray. Instead, turn transitions off for the frame the theme
// changes in, then back on so hover effects still animate.
let transTheme = () => {
  const root = document.documentElement;
  root.classList.add("theme-switching");
  window.requestAnimationFrame(() => {
    window.requestAnimationFrame(() => root.classList.remove("theme-switching"));
  });
};

// Screen readers hear which theme is on; the visible tooltip (title) stays "Change theme".
let labelThemeToggle = (theme) => {
  const toggle = document.getElementById("light-toggle");
  if (!toggle) return;
  const setting = determineThemeSetting();
  const current = setting == "system" ? "system (" + theme + ")" : setting;
  toggle.setAttribute("aria-label", "Change theme, now " + current);
};

// Determine the expected state of the theme toggle, which can be "dark", "light", or
// "system". Default is "system".
let determineThemeSetting = () => {
  let themeSetting = localStorage.getItem("theme");
  if (themeSetting != "dark" && themeSetting != "light" && themeSetting != "system") {
    themeSetting = "system";
  }
  return themeSetting;
};

// Determine the computed theme, which can be "dark" or "light". If the theme setting is
// "system", the computed theme is determined based on the user's system preference.
let determineComputedTheme = () => {
  let themeSetting = determineThemeSetting();
  if (themeSetting == "system") {
    const userPref = window.matchMedia;
    if (userPref && userPref("(prefers-color-scheme: dark)").matches) {
      return "dark";
    } else {
      return "light";
    }
  } else {
    return themeSetting;
  }
};

let initTheme = () => {
  // Attributes already set by inline script in <head>.
  // Apply component-level theming now that DOM is ready.
  applyTheme();

  const mode_toggle = document.getElementById("light-toggle");
  if (mode_toggle) {
    mode_toggle.addEventListener("click", function () {
      toggleThemeSetting();
    });
  }

  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", ({ matches }) => {
    applyTheme();
  });
};

// Self-initialize when loaded as deferred script
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", function () {
    initTheme();
  });
} else {
  initTheme();
}
