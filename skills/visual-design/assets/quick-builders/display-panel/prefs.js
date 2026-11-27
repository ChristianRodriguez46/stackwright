/* Display preferences: motion, theme, text size, link underlines.
   Load in <head> without defer so the saved choices apply before first paint:
     <link rel="stylesheet" href="shared/prefs.css">
     <script src="shared/prefs.js"></script>
   Pages read one attribute, <html data-motion="full|medium|light|still">,
   and listen for the "prefschange" event on document to restart or still
   their animations. The page's default motion weight comes from
   <html data-motion-default="full|medium|light"> (Medium if absent).
   Put an empty element with data-prefs-slot in the navigation to place the
   Display button there; without one it floats in the lower-left corner. */
(function () {
  "use strict";
  var KEY = "display-prefs";
  var DEFAULTS = { motion: "auto", theme: "auto", text: "default", links: "default" };
  var root = document.documentElement;
  var reduce = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;

  var GROUPS = [
    { key: "motion", legend: "Motion", hint: "Match my device follows your system setting for reduced motion.",
      options: [["auto", "Match my device"], ["full", "Full"], ["medium", "Medium"], ["light", "Light"], ["still", "Still"]] },
    { key: "theme", legend: "Theme",
      options: [["auto", "Match my device"], ["light", "Light"], ["dark", "Dark"]] },
    { key: "text", legend: "Text size",
      options: [["default", "Default"], ["large", "Large"]] },
    { key: "links", legend: "Links",
      options: [["default", "Default"], ["underline", "Always underline"]] }
  ];

  function read() {
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { saved = {}; }
    var prefs = {};
    for (var k in DEFAULTS) {
      var allowed = GROUPS.filter(function (g) { return g.key === k; })[0].options.map(function (o) { return o[0]; });
      prefs[k] = allowed.indexOf(saved[k]) !== -1 ? saved[k] : DEFAULTS[k];
    }
    return prefs;
  }

  function write(prefs) {
    try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) { /* storage blocked: the choice lasts for this page view */ }
  }

  function effectiveMotion(prefs) {
    if (prefs.motion !== "auto") return prefs.motion;
    if (reduce && reduce.matches) return "still";
    var d = root.getAttribute("data-motion-default");
    return d === "full" || d === "light" ? d : "medium";
  }

  var current = read();

  function apply() {
    root.setAttribute("data-motion", effectiveMotion(current));
    if (current.theme === "auto") root.removeAttribute("data-theme"); else root.setAttribute("data-theme", current.theme);
    if (current.text === "large") root.setAttribute("data-text", "large"); else root.removeAttribute("data-text");
    if (current.links === "underline") root.setAttribute("data-links", "underline"); else root.removeAttribute("data-links");
    document.dispatchEvent(new CustomEvent("prefschange", { detail: { prefs: current, motion: root.getAttribute("data-motion") } }));
  }

  apply();
  if (reduce && reduce.addEventListener) reduce.addEventListener("change", apply);

  window.SitePrefs = {
    get: function () { return Object.assign({}, current); },
    motion: function () { return root.getAttribute("data-motion"); },
    set: function (key, value) { current[key] = value; write(current); apply(); }
  };

  var NS = "http://www.w3.org/2000/svg";
  function icon(paths) {
    var svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 24 24"); svg.setAttribute("fill", "none"); svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "2"); svg.setAttribute("stroke-linecap", "round"); svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");
    paths.forEach(function (d) { var p = document.createElementNS(NS, "path"); p.setAttribute("d", d); svg.appendChild(p); });
    return svg;
  }
  /* Lucide (ISC): sliders-horizontal, x */
  var SLIDERS = ["M21 4h-7", "M10 4H3", "M21 12h-9", "M8 12H3", "M21 20h-5", "M12 20H3", "M14 2v4", "M8 10v4", "M16 18v4"];
  var CLOSE = ["M18 6 6 18", "m6 6 12 12"];

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    for (var a in attrs || {}) n.setAttribute(a, attrs[a]);
    if (text) n.textContent = text;
    return n;
  }

  function build() {
    var toggle = el("button", { type: "button", "class": "prefs-toggle", "aria-haspopup": "dialog", "aria-controls": "prefs-panel" });
    toggle.appendChild(icon(SLIDERS));
    toggle.appendChild(el("span", null, "Display"));

    var panel = el("dialog", { id: "prefs-panel", "class": "prefs-panel", "aria-labelledby": "prefs-title" });
    var head = el("div", { "class": "prefs-panel__head" });
    head.appendChild(el("h2", { id: "prefs-title" }, "Display settings"));
    var close = el("button", { type: "button", "class": "prefs-close" });
    close.appendChild(icon(CLOSE)); close.appendChild(el("span", null, "Close"));
    head.appendChild(close);
    panel.appendChild(head);
    panel.appendChild(el("p", { "class": "prefs-panel__intro" }, "Saved in this browser only. Changes apply right away."));

    GROUPS.forEach(function (g) {
      var fs = el("fieldset");
      fs.appendChild(el("legend", null, g.legend));
      var wrap = el("div", { "class": "prefs-options" });
      g.options.forEach(function (o) {
        var label = el("label");
        var input = el("input", { type: "radio", name: "prefs-" + g.key, value: o[0] });
        if (current[g.key] === o[0]) input.checked = true;
        input.addEventListener("change", function () { if (input.checked) window.SitePrefs.set(g.key, o[0]); });
        label.appendChild(input); label.appendChild(el("span", null, o[1]));
        wrap.appendChild(label);
      });
      fs.appendChild(wrap);
      if (g.hint) fs.appendChild(el("p", { "class": "prefs-hint" }, g.hint));
      panel.appendChild(fs);
    });

    var reset = el("button", { type: "button", "class": "prefs-reset" }, "Reset to defaults");
    reset.addEventListener("click", function () {
      current = Object.assign({}, DEFAULTS); write(current); apply();
      GROUPS.forEach(function (g) {
        panel.querySelectorAll('input[name="prefs-' + g.key + '"]').forEach(function (i) { i.checked = i.value === current[g.key]; });
      });
    });
    panel.appendChild(reset);

    toggle.addEventListener("click", function () {
      if (typeof panel.showModal === "function") { panel.showModal(); toggle.setAttribute("aria-expanded", "true"); }
    });
    close.addEventListener("click", function () { panel.close(); });
    panel.addEventListener("close", function () { toggle.setAttribute("aria-expanded", "false"); toggle.focus(); });
    panel.addEventListener("click", function (e) { if (e.target === panel) panel.close(); });
    toggle.setAttribute("aria-expanded", "false");

    var slot = document.querySelector("[data-prefs-slot]");
    if (slot) { toggle.classList.add("prefs-toggle--inline"); slot.appendChild(toggle); } else document.body.appendChild(toggle);
    document.body.appendChild(panel);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
