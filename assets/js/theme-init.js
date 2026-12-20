(function () {
  try {
    var t = localStorage.getItem("theme");
    if (!t) t = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", t);
    var meta = document.getElementById("theme-color");
    if (meta) meta.setAttribute("content", t === "dark" ? "#1d1d1d" : "#faf5e9");
  } catch (e) {}
})();
