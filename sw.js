/* Rollback: entfernt den Offline-Modus wieder von allen Geräten.
 * Diese Datei ersetzt den früheren Service Worker. Sie löscht alle gespeicherten
 * Daten des Infopfads, meldet den Service Worker ab und lädt offene Seiten neu.
 * Bitte mindestens einige Wochen online lassen, damit alle Geräte sie abrufen.
 */
self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k.indexOf("este-") === 0; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () {
      return self.registration.unregister();
    }).then(function () {
      return self.clients.matchAll({ type: "window" });
    }).then(function (clients) {
      clients.forEach(function (c) { c.navigate(c.url); });
    })
  );
});
