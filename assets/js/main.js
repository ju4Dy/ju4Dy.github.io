(function () {
  var root = document.documentElement;
  var toggle = document.getElementById("theme-toggle");
  var themeMeta = document.getElementById("theme-color");

  var syncThemeColor = function () {
    if (!themeMeta) return;
    themeMeta.setAttribute(
      "content",
      root.getAttribute("data-theme") === "dark" ? "#1d1d1d" : "#faf5e9"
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

(function () {
  var overlay = document.getElementById("search-overlay");
  var openBtn = document.getElementById("search-open");
  var closeBtn = document.getElementById("search-close");
  var input = document.getElementById("search-input");
  var resultsEl = document.getElementById("search-results");
  if (!overlay || !openBtn || !input || !resultsEl) return;

  var indexUrl = overlay.getAttribute("data-index") || "/index.json";
  var items = [];
  var indexPromise = null;
  var status = "idle";
  var active = -1;

  function loadIndex() {
    if (indexPromise) return indexPromise;
    status = "loading";
    indexPromise = fetch(indexUrl, { credentials: "same-origin" })
      .then(function (r) {
        if (!r.ok) throw new Error("search index");
        return r.json();
      })
      .then(function (data) {
        items = Array.isArray(data) ? data : data.items || [];
        status = "ready";
        return items;
      })
      .catch(function () {
        items = [];
        status = "error";
        return items;
      });
    return indexPromise;
  }

  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function hint(text) {
    resultsEl.innerHTML = '<p class="search-hint">' + esc(text) + "</p>";
    active = -1;
  }

  function snippet(item) {
    var text = item.description || item.content || "";
    return text.length > 170 ? text.slice(0, 167).trim() + "…" : text;
  }

  function render(query) {
    var q = query.trim().toLowerCase();
    if (!q) {
      hint("Type to search across writeups, CTFs, cheatsheets and articles.");
      return;
    }
    if (status === "idle") {
      hint("Loading search index…");
      loadIndex().then(function () { render(input.value); });
      return;
    }
    if (status === "loading") {
      hint("Loading search index…");
      return;
    }
    if (status === "error") {
      hint("Search is unavailable right now.");
      return;
    }

    var terms = q.split(/\s+/).filter(Boolean);
    var matched = [];
    items.forEach(function (item) {
      var title = (item.title || "").toLowerCase();
      var tags = (item.tags || []).join(" ").toLowerCase();
      var section = (item.section || "").toLowerCase();
      var desc = (item.description || "").toLowerCase();
      var content = (item.content || "").toLowerCase();
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i];
        var s = 0;
        if (title.indexOf(t) !== -1) s += 12;
        if (tags.indexOf(t) !== -1) s += 7;
        if (section.indexOf(t) !== -1) s += 4;
        if (desc.indexOf(t) !== -1) s += 4;
        if (content.indexOf(t) !== -1) s += 1;
        if (!s) { score = -1; break; }
        score += s;
      }
      if (score > 0) matched.push({ item: item, score: score });
    });

    matched.sort(function (a, b) { return b.score - a.score; });
    var top = matched.slice(0, 30);
    active = -1;
    if (!top.length) {
      hint('No results for "' + query.trim() + '".');
      return;
    }
    resultsEl.innerHTML = top.map(function (r) {
      var it = r.item;
      return '<a class="search-result" href="' + esc(it.url) + '">' +
        '<div class="search-result-meta">' + esc(it.section || "") + (it.date ? " · " + esc(it.date) : "") + "</div>" +
        '<div class="search-result-title">' + esc(it.title) + "</div>" +
        (snippet(it) ? '<p class="search-result-desc">' + esc(snippet(it)) + "</p>" : "") +
        "</a>";
    }).join("");
  }

  function openSearch() {
    overlay.hidden = false;
    document.body.classList.add("search-open");
    loadIndex();
    setTimeout(function () {
      input.focus();
      input.select();
      render(input.value);
    }, 20);
  }

  function closeSearch() {
    overlay.hidden = true;
    document.body.classList.remove("search-open");
    openBtn.focus();
  }

  function move(delta) {
    var links = resultsEl.querySelectorAll(".search-result");
    if (!links.length) return;
    if (active >= 0 && links[active]) links[active].classList.remove("is-active");
    active = (active + delta + links.length) % links.length;
    links[active].classList.add("is-active");
    if (links[active].scrollIntoView) links[active].scrollIntoView({ block: "nearest" });
  }

  openBtn.addEventListener("click", openSearch);
  if (closeBtn) closeBtn.addEventListener("click", closeSearch);
  overlay.addEventListener("mousedown", function (e) {
    if (e.target === overlay) closeSearch();
  });
  input.addEventListener("input", function () { render(input.value); });
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") {
      e.preventDefault();
      if (!items.length) loadIndex().then(function () { render(input.value); });
      move(1);
    } else if (e.key === "ArrowUp") {
      e.preventDefault();
      move(-1);
    } else if (e.key === "Enter") {
      var sel = resultsEl.querySelector(".search-result.is-active") || resultsEl.querySelector(".search-result");
      if (sel) {
        e.preventDefault();
        window.location.href = sel.getAttribute("href");
      }
    }
  });
  document.addEventListener("keydown", function (e) {
    var tag = ((e.target && e.target.tagName) || "").toLowerCase();
    var typing = tag === "input" || tag === "textarea" || (e.target && e.target.isContentEditable);
    if (e.key === "Escape" && !overlay.hidden) {
      closeSearch();
      return;
    }
    if ((e.key === "/" && !typing) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k")) {
      e.preventDefault();
      if (overlay.hidden) openSearch(); else input.focus();
    }
  });
})();
