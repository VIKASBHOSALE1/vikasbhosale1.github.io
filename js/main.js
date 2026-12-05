// Dashboard / diagram viewer (lightbox) for the Projects section
(function () {
  var lb = document.getElementById("lb");
  var im = lb.querySelector("img");
  var cp = lb.querySelector("span");

  function open(btn) {
    im.src = btn.querySelector("img").src;
    im.alt = btn.dataset.cap;
    cp.textContent = btn.dataset.cap;
    lb.classList.add("on");
  }
  function close() {
    lb.classList.remove("on");
    im.removeAttribute("src");
  }

  // Click a project image to enlarge it
  document.querySelectorAll(".shot").forEach(function (b) {
    b.addEventListener("click", function () { open(b); });
  });
  // "View Dashboard" / "View Diagram" buttons open the matching image
  document.querySelectorAll("[data-open]").forEach(function (b) {
    b.addEventListener("click", function () { document.getElementById(b.dataset.open).click(); });
  });
  lb.addEventListener("click", function (e) { if (e.target !== im) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
})();
