// Theme toggle and copy buttons for code blocks. The initial theme is set inline in head.html.
(function () {
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");

  function label() {
    if (toggle) toggle.textContent = root.dataset.theme === "dark" ? "light" : "dark";
  }

  if (toggle) {
    label();
    toggle.addEventListener("click", function () {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem("theme", root.dataset.theme); } catch (e) {}
      label();
    });
  }

  document.querySelectorAll(".prose pre").forEach(function (pre) {
    var button = document.createElement("button");
    button.type = "button";
    button.className = "copy-code";
    button.textContent = "copy";
    button.addEventListener("click", function () {
      var code = pre.querySelector("code") || pre;
      navigator.clipboard.writeText(code.innerText).then(function () {
        button.textContent = "copied";
        setTimeout(function () { button.textContent = "copy"; }, 1500);
      }, function () {
        button.textContent = "select + Ctrl+C";
      });
    });
    pre.appendChild(button);
  });
})();
