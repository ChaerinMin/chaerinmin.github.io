(function () {
  "use strict";
  var filters = document.querySelector(".publication-filters");
  if (!filters) return;
  var buttons = filters.querySelectorAll("button[data-filter]");
  var papers = document.querySelectorAll(".paper-box[data-research-area]");
  function selectFilter(category) {
    buttons.forEach(function (button) {
      button.setAttribute("aria-pressed", String(button.dataset.filter === category));
    });
    papers.forEach(function (paper) {
      paper.hidden = category !== "all" && paper.dataset.researchArea !== category;
    });
  }
  buttons.forEach(function (button) {
    button.addEventListener("click", function () { selectFilter(button.dataset.filter); });
  });
  selectFilter("all");
  filters.hidden = false;
})();
