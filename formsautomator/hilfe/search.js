/* FormsAutomator-Hilfe: Suche über alle Hilfeseiten einer Sprache.
 * Läuft komplett im Browser (kein fremder Dienst, keine Cookies). Der Index (search-index.js) wird
 * erst beim ersten Tippen geladen. Auf Seiten mit vielen aufklappbaren Fragen (FAQ) filtert das Feld
 * die Fragen zusätzlich direkt auf der Seite. Quelle: _src/fa-hilfe/search.js, kopiert von build.py.
 */
(function () {
  "use strict";

  // Sprungziel eine aufklappbare Frage? Dann aufklappen (gilt auch ohne Suche, z. B. faq.html#seriennummer).
  function openHashTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === "DETAILS") {
      el.open = true;
      el.scrollIntoView();
    }
  }
  window.addEventListener("hashchange", openHashTarget);
  openHashTarget();

  var box = document.querySelector(".search");
  if (!box) return;
  var input = box.querySelector("input");
  var out = box.querySelector(".results");
  var page = box.getAttribute("data-page");
  var L = {
    empty: box.getAttribute("data-l-empty"),
    one: box.getAttribute("data-l-one"),
    many: box.getAttribute("data-l-many"),
    other: box.getAttribute("data-l-other"),
    more: box.getAttribute("data-l-more"),
    faqCount: box.getAttribute("data-l-faq-count"),
    faqNone: box.getAttribute("data-l-faq-none")
  };
  box.hidden = false;

  // Viele aufklappbare Fragen auf dieser Seite → zusätzlich direkt filtern (FAQ).
  var faqItems = Array.prototype.slice.call(document.querySelectorAll("main details"));
  var inlineFilter = faqItems.length >= 6;

  function norm(s) {
    return s.toLowerCase()
      .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
      .normalize("NFD").replace(/[̀-ͯ]/g, "");
  }
  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function terms(q) {
    return norm(q).split(/[^a-z0-9]+/).filter(function (t) { return t.length >= 2; });
  }
  // Regex für die Hervorhebung im Originaltext: „ue“ trifft auch „ü“ usw.
  function highlighter(ts) {
    if (!ts.length) return null;
    var parts = ts.map(function (t) {
      return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")
        .replace(/ae/g, "(?:ae|ä)").replace(/oe/g, "(?:oe|ö)").replace(/ue/g, "(?:ue|ü)").replace(/ss/g, "(?:ss|ß)");
    });
    return new RegExp("(" + parts.join("|") + ")", "gi");
  }
  function snippet(text, re) {
    re.lastIndex = 0;
    var m = re.exec(text);
    var start = 0, end = Math.min(text.length, 160);
    if (m) {
      start = Math.max(0, m.index - 60);
      end = Math.min(text.length, m.index + 120);
      if (start > 0) { var sp = text.indexOf(" ", start); if (sp > 0 && sp < m.index) start = sp + 1; }
    }
    if (end < text.length) { var sp2 = text.lastIndexOf(" ", end); if (sp2 > start) end = sp2; }
    var s = esc(text.slice(start, end));
    re.lastIndex = 0;
    s = s.replace(re, "<mark>$1</mark>");
    return (start > 0 ? "… " : "") + s + (end < text.length ? " …" : "");
  }
  function mark(text, re) {
    re.lastIndex = 0;
    return esc(text).replace(re, "<mark>$1</mark>");
  }

  var index = null, prepared = null, loading = false;
  function load(then) {
    if (index) { then(); return; }
    if (window.FA_HELP_INDEX) { prepare(); then(); return; }
    if (loading) return;
    loading = true;
    var s = document.createElement("script");
    s.src = box.getAttribute("data-index");
    s.onload = function () { prepare(); then(); };
    document.head.appendChild(s);
  }
  function prepare() {
    index = window.FA_HELP_INDEX || [];
    prepared = index.map(function (e) {
      return { e: e, t: norm(e.t), s: norm(e.s || ""), x: norm(e.x || "") };
    });
  }
  function startsWord(hay, t) {
    var i = hay.indexOf(t);
    while (i >= 0) {
      if (i === 0 || !/[a-z0-9]/.test(hay.charAt(i - 1))) return true;
      i = hay.indexOf(t, i + 1);
    }
    return false;
  }
  function score(p, ts) {
    var total = 0;
    for (var i = 0; i < ts.length; i++) {
      var t = ts[i], sc = 0;
      if (p.s.indexOf(t) >= 0) sc += startsWord(p.s, t) ? 14 : 8;
      if (p.t.indexOf(t) >= 0) sc += startsWord(p.t, t) ? 8 : 4;
      if (p.x.indexOf(t) >= 0) {
        var n = p.x.split(t).length - 1;
        sc += Math.min(n, 5) + (startsWord(p.x, t) ? 2 : 0);
      }
      if (!sc) return 0;            // jedes Suchwort muss vorkommen
      total += sc;
    }
    return total + (p.e.k === "q" ? 2 : 0);
  }

  // FAQ direkt auf der Seite filtern; liefert die Zahl der passenden Fragen.
  var openedByFilter = [];
  function filterInline(ts) {
    openedByFilter.forEach(function (d) { d.open = false; });
    openedByFilter = [];
    var shown = 0;
    faqItems.forEach(function (d) {
      var hit = !ts.length || ts.every(function (t) { return norm(d.textContent).indexOf(t) >= 0; });
      d.hidden = !hit;
      if (hit) shown++;
    });
    if (ts.length && shown <= 4) {
      faqItems.forEach(function (d) { if (!d.hidden && !d.open) { d.open = true; openedByFilter.push(d); } });
    }
    // Abschnittsüberschriften ohne sichtbare Frage ausblenden.
    Array.prototype.forEach.call(document.querySelectorAll("main h2"), function (h) {
      var el = h.nextElementSibling, any = false, hasDetails = false;
      while (el && el.tagName !== "H2") {
        if (el.tagName === "DETAILS") { hasDetails = true; if (!el.hidden) any = true; }
        el = el.nextElementSibling;
      }
      h.hidden = ts.length > 0 && hasDetails && !any;
    });
    var toc = document.querySelector("main .toc");
    if (toc) toc.hidden = ts.length > 0;
    return shown;
  }

  function run() {
    var q = input.value.trim();
    var ts = terms(q);
    var faqShown = inlineFilter ? filterInline(ts) : 0;
    if (!ts.length) { out.innerHTML = ""; return; }
    load(function () {
      if (terms(input.value.trim()).join(" ") !== ts.join(" ")) return;   // inzwischen weitergetippt
      var re = highlighter(ts);
      var hits = [];
      prepared.forEach(function (p) {
        if (inlineFilter && p.e.u.split("#")[0] === page) return;      // steht schon gefiltert auf der Seite
        var sc = score(p, ts);
        if (sc) hits.push({ p: p, sc: sc });
      });
      hits.sort(function (a, b) { return b.sc - a.sc; });
      // Seiten-Eintrag weglassen, wenn dieselbe Seite schon mit einem genaueren Treffer (Abschnitt/Frage) da ist.
      var pagesWithDetail = {};
      hits.forEach(function (h) { if (h.p.e.k !== "p") pagesWithDetail[h.p.e.u.split("#")[0]] = true; });
      hits = hits.filter(function (h) { return h.p.e.k !== "p" || !pagesWithDetail[h.p.e.u]; });
      var max = inlineFilter ? 5 : 8;
      var shown = hits.slice(0, max);
      var list = "<ol>" + shown.map(function (h) {
        var e = h.p.e;
        var title = e.s ? esc(e.t) + " › " + mark(e.s, re) : mark(e.t, re);
        return '<li><a href="' + esc(e.u) + '"><span class="r-t">' + title + '</span><span class="r-x">' +
          snippet(e.x || "", re) + "</span></a></li>";
      }).join("") + "</ol>";
      var html;
      if (inlineFilter) {
        // FAQ: Die gefilterten Fragen stehen direkt darunter; andere Seiten nur eingeklappt (außer ohne FAQ-Treffer).
        if (faqShown) {
          html = '<p class="r-note">' + L.faqCount.replace("{n}", faqShown) + "</p>";
          if (shown.length) html += '<details class="r-more"><summary>' + L.more.replace("{n}", shown.length) + "</summary>" + list + "</details>";
        } else if (shown.length) {
          html = '<p class="r-note">' + L.faqNone + " " + L.other + "</p>" + list;
        } else {
          html = '<p class="r-note">' + L.empty + "</p>";
        }
      } else if (shown.length) {
        html = '<p class="r-note">' + (hits.length === 1 ? L.one : L.many.replace("{n}", hits.length)) + "</p>" + list;
      } else {
        html = '<p class="r-note">' + L.empty + "</p>";
      }
      out.innerHTML = html;
    });
  }

  var timer = null;
  input.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 120); });
  input.addEventListener("focus", function () { load(function () {}); });
  input.addEventListener("keydown", function (ev) {
    var links = out.querySelectorAll("a");
    if (ev.key === "Enter" && links.length) { ev.preventDefault(); links[0].click(); }
    else if (ev.key === "ArrowDown" && links.length) { ev.preventDefault(); links[0].focus(); }
    else if (ev.key === "Escape") { input.value = ""; run(); }
  });
  out.addEventListener("keydown", function (ev) {
    var links = Array.prototype.slice.call(out.querySelectorAll("a"));
    var i = links.indexOf(document.activeElement);
    if (i < 0) return;
    if (ev.key === "ArrowDown" && i + 1 < links.length) { ev.preventDefault(); links[i + 1].focus(); }
    else if (ev.key === "ArrowUp") { ev.preventDefault(); (i > 0 ? links[i - 1] : input).focus(); }
    else if (ev.key === "Escape") { input.focus(); }
  });

  // Suchbegriff aus der Adresse übernehmen (…/faq.html?q=SharePoint).
  var pre = new URLSearchParams(location.search).get("q");
  if (pre) { input.value = pre; run(); }
  else if (input.value) { run(); }   // Zurück-Navigation: Browser hat den Text wiederhergestellt
})();
