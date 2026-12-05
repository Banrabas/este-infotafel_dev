/* Service Worker – Digitaler Informationspfad Este
 * AUTOMATISCH ERZEUGT von build.py aus sw-template.js – nicht direkt bearbeiten. Änderungen bitte in sw-template.js vornehmen.
 *
 * - Seiten, CSS, JS: zuerst aus dem Netz (max. 3 s), sonst aus dem Speicher → immer aktuell, wenn Netz da ist
 * - Bilder: sofort aus dem Speicher, im Hintergrund aktualisieren
 * - OSM-Kartenkacheln: nur bereits angesehene werden gespeichert (max. TILE_MAX),
 *   kein Vorab-Download (OSM-Nutzungsrichtlinie)
 */
"use strict";
var VERSION = "a40b16b4eb";
var CACHE = "este-" + VERSION;
var TILES = "este-tiles";
var TILE_MAX = 300;
var PRECACHE = ["./", "index.html", "station-1.html", "station-2.html", "station-3.html", "station-4.html", "kiesbett.html", "forelle.html", "fischotter.html", "eisvogel.html", "totholz.html", "springkraut.html", "impressum.html", "datenschutz.html", "404.html", "css/style.css", "js/main.js", "js/map.js", "vendor/leaflet/leaflet.js", "vendor/leaflet/leaflet.css", "vendor/fonts/atkinson-hyperlegible-next.woff2", "vendor/fonts/newsreader.woff2", "manifest.webmanifest", "assets/logo.svg", "assets/icon-192.png", "assets/apple-touch-icon.png", "assets/hero.svg", "assets/station-1-0.svg", "assets/station-2-0.svg", "assets/station-3-0.svg", "assets/station-4-0.svg", "assets/kiesbett-0.svg", "assets/forelle-0.svg", "assets/fischotter-0.svg", "assets/eisvogel-0.svg", "assets/totholz-0.svg", "assets/springkraut-0.svg"];

self.addEventListener("install", function (event) {
  event.waitUntil(
    caches.open(CACHE).then(function (cache) {
      // cache: "reload" umgeht den HTTP-Cache, damit wirklich die neue Version gespeichert wird
      return cache.addAll(PRECACHE.map(function (u) { return new Request(u, { cache: "reload" }); }));
    }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (k) {
        if (k.indexOf("este-") === 0 && k !== CACHE && k !== TILES) return caches.delete(k);
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

function timeout(ms) {
  return new Promise(function (_, reject) { setTimeout(function () { reject(new Error("timeout")); }, ms); });
}

/* Seiten, CSS, JS: Netz zuerst, Rückfall auf Speicher */
function page(req, isNav) {
  var net = fetch(req).then(function (res) {
    if (res.ok) {
      var copy = res.clone();
      caches.open(CACHE).then(function (c) { c.put(req, copy); });
    }
    return res;
  });
  return Promise.race([net, timeout(3000)]).catch(function () {
    return caches.match(req, { ignoreSearch: true }).then(function (hit) {
      if (hit) return hit;
      return net.catch(function () {
        if (!isNav) return Response.error();
        return caches.match("404.html").then(function (nf) {
          return nf || new Response("Offline", { status: 503, headers: { "Content-Type": "text/plain; charset=utf-8" } });
        });
      });
    });
  });
}

/* Bilder und übrige Dateien: Speicher zuerst, im Hintergrund aktualisieren */
function asset(req, event) {
  return caches.open(CACHE).then(function (cache) {
    return cache.match(req, { ignoreSearch: true }).then(function (hit) {
      var net = fetch(req).then(function (res) {
        if (res.ok) cache.put(req, res.clone());
        return res;
      });
      if (hit) {
        event.waitUntil(net.catch(function () {}));
        return hit;
      }
      return net;
    });
  });
}

/* Kartenkacheln: Speicher zuerst, sonst Netz und speichern (begrenzt) */
function tile(req) {
  return caches.open(TILES).then(function (cache) {
    return cache.match(req).then(function (hit) {
      if (hit) return hit;
      return fetch(req).then(function (res) {
        if (res.ok && res.type !== "opaque") {
          cache.put(req, res.clone()).then(function () { trim(cache); });
        }
        return res;
      });
    });
  });
}

function trim(cache) {
  cache.keys().then(function (keys) {
    var extra = keys.length - TILE_MAX;
    for (var i = 0; i < extra; i++) cache.delete(keys[i]);
  });
}

self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);

  if (url.hostname === "tile.openstreetmap.org") {
    event.respondWith(tile(req));
    return;
  }
  if (url.origin !== self.location.origin) return;

  var isNav = req.mode === "navigate" || (req.headers.get("accept") || "").indexOf("text/html") !== -1;
  if (isNav || /\.(css|js|webmanifest)$/.test(url.pathname)) {
    event.respondWith(page(req, isNav));
  } else {
    event.respondWith(asset(req, event));
  }
});
