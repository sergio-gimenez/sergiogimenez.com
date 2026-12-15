// Theme toggle, copy buttons for code blocks and the kind filter on the Articles page. The initial theme is set inline in head.html.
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

  // Articles filter: the buttons hide the other kinds. Without JS every entry stays shown.
  var filter = document.querySelector("[data-filter]");
  if (filter) {
    var entries = document.querySelectorAll(".feed .entry");
    var buttons = filter.querySelectorAll("button");
    var show = function (kind) {
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.kind === kind)); });
      entries.forEach(function (e) { e.hidden = kind !== "" && e.dataset.kind !== kind; });
    };
    buttons.forEach(function (b) {
      var n = b.dataset.kind ? document.querySelectorAll('.feed .entry[data-kind="' + b.dataset.kind + '"]').length : entries.length;
      b.insertAdjacentHTML("beforeend", ' <span class="count">' + n + "</span>");
      b.addEventListener("click", function () { show(b.dataset.kind); });
    });
    filter.hidden = false;
  }
})();
