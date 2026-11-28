// Stack diagram chips: click one to show what it does (_projects/fun_home_assistant.md).
(function () {
  function closeAll() {
    document.querySelectorAll(".hass-chip.active").forEach(function (c) {
      c.classList.remove("active");
    });
    document.querySelectorAll(".hass-node-detail.open").forEach(function (d) {
      d.classList.remove("open");
      d.innerHTML = "";
    });
  }

  document.querySelectorAll(".hass-chip").forEach(function (chip) {
    chip.addEventListener("click", function (e) {
      e.stopPropagation();
      var layer = chip.closest(".hass-layer");
      var detail = layer.querySelector(".hass-node-detail");
      var wasActive = chip.classList.contains("active");
      closeAll();
      if (!wasActive) {
        chip.classList.add("active");
        detail.innerHTML = "<strong>" + chip.dataset.title + "</strong>: " + chip.dataset.desc;
        detail.classList.add("open");
      }
    });
  });

  document.addEventListener("click", function (e) {
    if (!e.target.closest(".hass-diagram")) {
      closeAll();
    }
  });
})();
