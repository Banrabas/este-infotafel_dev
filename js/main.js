/* Digitaler Informationspfad Este – Schriftgröße, Hell/Dunkel, Offline-Modus und Bildbetrachter */
(function () {
  "use strict";
  var root = document.documentElement;

  /* ---------- Schriftgröße (3 Stufen, wird im Browser gemerkt) ---------- */
  var KEY = "este-fs";
  var names = ["normal", "groß", "sehr groß"];
  var btn = document.getElementById("fs");
  function level() { return +(root.dataset.fs || 0); }
  function label() {
    if (btn) btn.setAttribute("aria-label", "Schriftgröße ändern, aktuell: " + names[level()]);
  }
  label();
  if (btn) {
    btn.addEventListener("click", function () {
      var lv = (level() + 1) % 3;
      if (lv) root.dataset.fs = lv; else delete root.dataset.fs;
      try { localStorage.setItem(KEY, lv); } catch (e) {}
      label();
    });
  }

  /* ---------- Laichzeit-Hinweis: in den Laichmonaten zusätzlich "jetzt!" ---------- */
  var m = new Date().getMonth() + 1;
  Array.prototype.forEach.call(document.querySelectorAll(".warn[data-months]"), function (w) {
    if (("," + w.getAttribute("data-months") + ",").indexOf("," + m + ",") !== -1) {
      w.classList.add("now");
      var n = w.querySelector(".warn-now");
      if (n) n.hidden = false;
    }
  });

  /* ---------- Hell / Dunkel (folgt dem System, bis man selbst umschaltet) ---------- */
  var tb = document.getElementById("theme");
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function isDark() {
    var t = root.dataset.theme;
    return t ? t === "dark" : !!(mq && mq.matches);
  }
  function syncTheme() {
    if (!tb) return;
    var d = isDark();
    tb.setAttribute("aria-pressed", d ? "true" : "false");
    tb.setAttribute("aria-label", d ? "Hellen Modus einschalten" : "Dunkelmodus einschalten");
    tb.title = tb.getAttribute("aria-label");
  }
  syncTheme();
  if (tb) {
    tb.addEventListener("click", function () {
      var next = isDark() ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("este-theme", next); } catch (e) {}
      syncTheme();
    });
  }
  if (mq) {
    if (mq.addEventListener) mq.addEventListener("change", syncTheme);
    else if (mq.addListener) mq.addListener(syncTheme);
  }

  /* ---------- Offline-Modus (Service Worker) ---------- */
  function toast(text) {
    var t = document.createElement("div");
    t.className = "toast";
    t.setAttribute("role", "status");
    t.textContent = text;
    document.body.appendChild(t);
    setTimeout(function () { t.classList.add("out"); }, 4500);
    setTimeout(function () { t.remove(); }, 5200);
  }
  var bar = document.createElement("div");
  bar.className = "offline-bar";
  bar.setAttribute("role", "status");
  bar.textContent = "Offline – gespeicherte Version";
  function netState() {
    var off = navigator.onLine === false;
    root.classList.toggle("is-offline", off);
    if (off && !bar.isConnected) document.body.appendChild(bar);
    if (!off && bar.isConnected) bar.remove();
  }
  window.addEventListener("online", netState);
  window.addEventListener("offline", netState);
  netState();

  if ("serviceWorker" in navigator && location.protocol !== "file:") {
    navigator.serviceWorker.register("sw.js").then(function () {
      return navigator.serviceWorker.ready;
    }).then(function () {
      var seen = null;
      try { seen = localStorage.getItem("este-offline"); } catch (e) {}
      if (!seen) {
        toast("✓ Der Pfad ist jetzt offline verfügbar");
        try { localStorage.setItem("este-offline", "1"); } catch (e) {}
      }
    }).catch(function () {});
  }

  /* Galeriebilder auf Wunsch speichern (der Service Worker legt sie beim Abruf ab) */
  var sg = document.getElementById("save-gallery"), st = document.getElementById("save-status");
  if (sg && st) {
    if (!("serviceWorker" in navigator) || location.protocol === "file:") {
      sg.hidden = true;
    } else {
      sg.addEventListener("click", function () {
        var urls = JSON.parse(sg.getAttribute("data-urls") || "[]"), done = 0, failed = 0;
        sg.disabled = true;
        st.textContent = "Bilder werden gespeichert … 0 von " + urls.length;
        navigator.serviceWorker.ready.then(function () {
          return Promise.all(urls.map(function (u) {
            return fetch(u).then(function (r) { if (!r.ok) failed++; }, function () { failed++; })
              .then(function () { done++; st.textContent = "Bilder werden gespeichert … " + done + " von " + urls.length; });
          }));
        }).then(function () {
          st.textContent = failed ? "Einige Bilder konnten nicht gespeichert werden. Bitte mit Internet erneut versuchen."
                                  : "✓ Alle " + urls.length + " Bilder sind gespeichert.";
          sg.disabled = false;
        });
      });
    }
  }

  /* ---------- Bildbetrachter ---------- */
  var items = Array.prototype.slice.call(document.querySelectorAll(".g"));
  if (!items.length || typeof HTMLDialogElement !== "function") return;

  var d = document.createElement("dialog");
  d.className = "lb";
  d.setAttribute("aria-label", "Bildbetrachter");
  d.innerHTML =
    '<div class="lb-top"><span class="lb-count" aria-live="polite"></span>' +
    '<button type="button" class="lb-close" aria-label="Schließen">✕</button></div>' +
    '<div class="lb-stage">' +
    '<button type="button" class="lb-nav lb-prev" aria-label="Vorheriges Bild">‹</button>' +
    '<img alt="">' +
    '<button type="button" class="lb-nav lb-next" aria-label="Nächstes Bild">›</button></div>' +
    '<p class="lb-cap"></p>';
  document.body.appendChild(d);

  var im = d.querySelector("img"), cap = d.querySelector(".lb-cap"), cnt = d.querySelector(".lb-count");
  var cur = 0, opener = null;

  function show(i) {
    cur = (i + items.length) % items.length;
    var g = items[cur];
    im.src = g.dataset.src;
    im.alt = g.dataset.cap || "";
    cap.textContent = g.dataset.cap || "";
    cnt.textContent = "Bild " + (cur + 1) + " von " + items.length;
  }
  function close() { d.close(); }

  items.forEach(function (g, i) {
    g.addEventListener("click", function () { opener = g; show(i); d.showModal(); });
  });
  d.querySelector(".lb-close").addEventListener("click", close);
  d.querySelector(".lb-prev").addEventListener("click", function () { show(cur - 1); });
  d.querySelector(".lb-next").addEventListener("click", function () { show(cur + 1); });
  d.addEventListener("click", function (e) { if (e.target === d || e.target.classList.contains("lb-stage")) close(); });
  d.addEventListener("close", function () { if (opener) opener.focus(); });
  d.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") show(cur - 1);
    if (e.key === "ArrowRight") show(cur + 1);
  });

  /* Wischen auf dem Smartphone */
  var x0 = null;
  d.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  d.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
    x0 = null;
  }, { passive: true });
})();
