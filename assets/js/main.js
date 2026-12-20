(function () {
  var root = document.documentElement;
  var toggle = document.getElementById("theme-toggle");
  var themeMeta = document.getElementById("theme-color");

  var syncThemeColor = function () {
    if (!themeMeta) return;
    themeMeta.setAttribute(
      "content",
      root.getAttribute("data-theme") === "dark" ? "#0b0d12" : "#fbfbfa"
    );
  };

  syncThemeColor();

  if (toggle) {
    var updateToggle = function () {
      var dark = root.getAttribute("data-theme") === "dark";
      var label = dark ? "Switch to light mode" : "Switch to dark mode";
      toggle.setAttribute("aria-label", label);
      toggle.setAttribute("title", label);
    };

    updateToggle();

    toggle.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("theme", next);
      } catch (e) {}
      syncThemeColor();
      updateToggle();
    });
  }

  document.querySelectorAll(".prose .highlight").forEach(function (block) {
    var code = block.querySelector("code");
    if (!code) return;

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.textContent = "copy";
    btn.setAttribute("aria-label", "Copy code to clipboard");
    block.appendChild(btn);

    btn.addEventListener("click", function () {
      var text = code.innerText;
      var done = function () {
        btn.textContent = "copied";
        setTimeout(function () {
          btn.textContent = "copy";
        }, 1500);
      };

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(function () {});
      } else {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        try {
          document.execCommand("copy");
          done();
        } catch (e) {}
        document.body.removeChild(ta);
      }
    });
  });

  var bar = document.getElementById("reading-progress");
  var article = document.querySelector(".article");

  if (bar && article) {
    var updateBar = function () {
      var rect = article.getBoundingClientRect();
      var total = rect.height - window.innerHeight;
      var scrolled = Math.min(Math.max(-rect.top, 0), Math.max(total, 1));
      bar.style.width = total > 0 ? (scrolled / total) * 100 + "%" : "0%";
    };

    window.addEventListener("scroll", updateBar, { passive: true });
    window.addEventListener("resize", updateBar);
    updateBar();
  }

  var input = document.getElementById("post-filter");
  var list = document.getElementById("post-list");

  if (input && list) {
    var cards = Array.prototype.slice.call(list.querySelectorAll(".post-card"));
    var empty = document.getElementById("no-results");
    var count = document.getElementById("post-count");
    var total = cards.length;

    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      var visible = 0;

      cards.forEach(function (card) {
        var match = !q || card.textContent.toLowerCase().indexOf(q) !== -1;
        card.hidden = !match;
        if (match) visible++;
      });

      if (empty) empty.hidden = visible !== 0;
      if (count) {
        count.textContent = q
          ? visible + " of " + total + " entries"
          : total + " entries";
      }
    });
  }
})();
