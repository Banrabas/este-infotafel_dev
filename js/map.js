/* Digitaler Informationspfad Este – interaktive OpenStreetMap-Karte
 *
 * Leaflet (vendor/leaflet/) und die Kartenkacheln werden erst geladen, wenn der
 * Kartenbereich in die Nähe des sichtbaren Bereichs gescrollt wird. Bis dahin –
 * und ohne JavaScript – bleibt die schematische Karte sichtbar.
 * Die Stationsdaten stehen im Attribut data-points (erzeugt von build.py).
 */
(function () {
  "use strict";
  var box = document.querySelector(".map[data-points]");
  if (!box) return;

  var TILES = "https://tile.openstreetmap.org/{z}/{x}/{y}.png";
  var ATTR = '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>-Mitwirkende';
  var started = false;

  function loadLeaflet(done) {
    if (window.L) return done();
    var css = document.createElement("link");
    css.rel = "stylesheet";
    css.href = "vendor/leaflet/leaflet.css";
    document.head.appendChild(css);
    var js = document.createElement("script");
    js.src = "vendor/leaflet/leaflet.js";
    js.onload = done;
    document.head.appendChild(js);
  }

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  function start() {
    if (started) return;
    started = true;
    loadLeaflet(build);
  }

  function build() {
    var pts;
    try { pts = JSON.parse(box.getAttribute("data-points")); } catch (e) { return; }
    if (!pts || !pts.length) return;
    var act = +box.getAttribute("data-active");
    var rel = (box.getAttribute("data-related") || "").split(",").filter(Boolean).map(Number);
    var L = window.L;

    box.innerHTML = "";
    box.classList.add("map-live");
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Interaktive Karte (OpenStreetMap)");

    var el = document.createElement("div");
    el.className = "lmap";
    box.appendChild(el);
    var msg = document.createElement("p");
    msg.className = "map-msg";
    msg.setAttribute("aria-live", "polite");

    var touch = L.Browser.touch && L.Browser.mobile;
    var map = L.map(el, { scrollWheelZoom: false, dragging: !touch, tap: false });
    map.attributionControl.setPrefix('<a href="https://leafletjs.com">Leaflet</a>');
    L.tileLayer(TILES, { maxZoom: 19, attribution: ATTR, crossOrigin: true }).addTo(map);
    if (navigator.onLine === false) {
      msg.textContent = "Offline: Es werden nur Kartenausschnitte angezeigt, die vorher schon einmal geladen wurden. Stationen und „Mein Standort“ funktionieren trotzdem.";
    }

    /* Vereinfachte Verbindungslinie der Stationen (gerade Linien, nicht der echte Weg) */
    var line = pts.map(function (p) { return [p.lat, p.lon]; });
    if (line.length > 1) {
      L.polyline(line, { color: "#1F4D3A", weight: 3, opacity: 0.75, dashArray: "6 9", interactive: false }).addTo(map);
    }

    var activeMarker = null, relMarkers = [];
    pts.forEach(function (p) {
      var on = p.n === act;
      var isRel = !on && rel.indexOf(p.n) !== -1;
      var also = p.a && p.a.length ? "<br><small>Auch hier: " + p.a.map(esc).join(", ") + "</small>" : "";
      var m = L.marker([p.lat, p.lon], {
        icon: L.divIcon({ className: "pin" + (on ? " pin-on" : isRel ? " pin-rel" : ""), html: "<span>" + p.n + "</span>", iconSize: [38, 38], iconAnchor: [19, 19], popupAnchor: [0, -16] }),
        title: "Station " + p.n + ": " + p.t,
        alt: "Station " + p.n + ": " + p.t,
        zIndexOffset: on ? 1000 : isRel ? 500 : 0
      }).addTo(map);
      m.bindPopup(on
        ? '<strong>Sie sind hier</strong><br>Station ' + p.n + ": " + esc(p.t) + also
        : '<strong>Station ' + p.n + '</strong><br><a href="' + esc(p.u) + '">' + esc(p.t) + " →</a>" + also);
      if (on) activeMarker = m;
      if (isRel) relMarkers.push(m);
    });

    if (relMarkers.length) {
      var rb = L.latLngBounds(relMarkers.map(function (m) { return m.getLatLng(); }));
      if (activeMarker) rb.extend(activeMarker.getLatLng());
      map.fitBounds(rb, { paddingTopLeft: [50, 70], paddingBottomRight: [50, touch ? 110 : 50], maxZoom: 16 });
    } else if (activeMarker) {
      map.setView(activeMarker.getLatLng(), 16);
      activeMarker.openPopup();
    } else {
      map.fitBounds(L.latLngBounds(line), { paddingTopLeft: [50, 70], paddingBottomRight: [50, touch ? 110 : 50], maxZoom: 16 });
    }

    /* Button „Mein Standort“ – fragt die Position erst nach Antippen ab */
    var Locate = L.Control.extend({
      options: { position: "topright" },
      onAdd: function () {
        var b = L.DomUtil.create("button", "map-locate");
        b.type = "button";
        b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zm9 3h-2.1A7 7 0 0 0 13 5.1V3h-2v2.1A7 7 0 0 0 5.1 11H3v2h2.1a7 7 0 0 0 5.9 5.9V21h2v-2.1a7 7 0 0 0 5.9-5.9H21zm-9 6a5 5 0 1 1 0-10 5 5 0 0 1 0 10z"/></svg><span>Mein Standort</span>';
        L.DomEvent.disableClickPropagation(b);
        L.DomEvent.on(b, "click", function () {
          msg.textContent = "Standort wird ermittelt …";
          map.locate({ setView: false, enableHighAccuracy: true, timeout: 15000 });
        });
        return b;
      }
    });
    new Locate().addTo(map);

    var me = null;
    map.on("locationfound", function (e) {
      map.closePopup();
      if (me) map.removeLayer(me);
      me = L.layerGroup([
        L.circle(e.latlng, { radius: e.accuracy, color: "#2A6D8A", weight: 1, fillOpacity: 0.12, interactive: false }),
        L.circleMarker(e.latlng, { radius: 8, color: "#fff", weight: 3, fillColor: "#2A6D8A", fillOpacity: 1 }).bindTooltip("Ihr Standort")
      ]).addTo(map);
      var b = L.latLngBounds([e.latlng]);
      if (activeMarker) b.extend(activeMarker.getLatLng()); else b.extend(L.latLngBounds(line));
      map.fitBounds(b, { paddingTopLeft: [40, 70], paddingBottomRight: [40, 40], maxZoom: 17 });
      msg.textContent = "Ihr Standort wird als blauer Punkt angezeigt.";
    });
    map.on("locationerror", function () {
      msg.textContent = "Der Standort konnte nicht ermittelt werden. Bitte Standortfreigabe im Browser prüfen.";
    });

    /* Auf dem Smartphone: Karte erst nach Antippen verschiebbar, damit die Seite normal scrollt */
    if (touch) {
      var hint = document.createElement("button");
      hint.type = "button";
      hint.className = "map-hint";
      hint.textContent = "Antippen, um die Karte zu bewegen";
      box.appendChild(hint);
      hint.addEventListener("click", function () {
        map.dragging.enable();
        hint.remove();
      });
    }

    box.parentNode.insertBefore(msg, box.nextSibling);
  }

  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (en) { return en.isIntersecting; })) { io.disconnect(); start(); }
    }, { rootMargin: "300px 0px" });
    io.observe(box);
  } else {
    window.addEventListener("load", start);
  }
})();
