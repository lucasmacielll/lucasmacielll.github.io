// Reveals sections as they scroll into view. If IntersectionObserver isn't
// there, or the visitor asked for reduced motion, everything just shows.
(function () {
  "use strict";

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  var targets = document.querySelectorAll(".reveal");
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function showAll() {
    Array.prototype.forEach.call(targets, function (el) {
      el.classList.add("is-in");
    });
  }

  if (reduced || !("IntersectionObserver" in window)) {
    showAll();
    return;
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-in");
      observer.unobserve(entry.target);
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });

  Array.prototype.forEach.call(targets, function (el, i) {
    el.style.transitionDelay = Math.min(i, 3) * 70 + "ms";
    observer.observe(el);
  });
})();
