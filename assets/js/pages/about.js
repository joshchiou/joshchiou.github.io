// Homepage (_layouts/about.liquid).
// Count-up on the stats above. The HTML already holds the real numbers, so crawlers and
// no-JS visitors read them; the animation only runs for a visible tab, writes nothing until
// its first frame has advanced, and a timer puts the real number back even if frames stop.
(function () {
  var els = document.querySelectorAll("#stat-papers, #stat-citations, #stat-hindex");
  var DURATION = 1200;
  var skip =
    document.visibilityState !== "visible" ||
    window.matchMedia("(prefers-reduced-motion: reduce)").matches ||
    /bot|crawl|spider|slurp|lighthouse|headless/i.test(navigator.userAgent);
  var animated = false;

  function animateCountUp(el) {
    var final = el.textContent;
    var target = parseInt(final.replace(/,/g, ""), 10);
    if (isNaN(target) || target <= 0) return;
    var startTime = null;
    function step(ts) {
      if (startTime === null) startTime = ts;
      var progress = Math.min((ts - startTime) / DURATION, 1);
      if (progress > 0) {
        var eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = progress < 1 ? Math.round(eased * target).toLocaleString("en-US") : final;
      }
      if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
    setTimeout(function () {
      el.textContent = final;
    }, DURATION + 200);
  }

  function triggerCountUp() {
    if (animated || skip) return;
    animated = true;
    els.forEach(animateCountUp);
  }

  var bar = document.querySelector(".about-hero-bar");
  if (bar) {
    var observer = new MutationObserver(function (mutations) {
      mutations.forEach(function (m) {
        if (m.target.classList.contains("visible")) {
          triggerCountUp();
          observer.disconnect();
        }
      });
    });
    observer.observe(bar, { attributes: true, attributeFilter: ["class"] });
    if (bar.classList.contains("visible")) triggerCountUp();
  }
})();
