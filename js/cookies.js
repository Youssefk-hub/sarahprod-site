/* Bandeau cookies Sarah Prod.
   Le bandeau n'apparaît que si un outil de mesure est configuré ci-dessous.
   Aucun traceur n'est chargé avant l'accord du visiteur. Choix gardé 6 mois. */
(function () {
  var CONFIG = {
    ga4: "G-8DJ7SY39JZ",      // identifiant Google Analytics (propriété suivie par Youssef)
    ga4Ancien: "G-EVM16W30VM", // ancienne propriété, gardée en parallèle pour ne pas couper son historique
    pixelMeta: "1121838207525708",  // identifiant du pixel Meta (portfolio Flash dance)
    pixelMetaSarahProd: "1411203887777463", // pixel du compte pub Sarah Prod : reçoit les mêmes visites et clics billetterie
    pixelMetaLDJ: "1904302550983974", // pixel du compte pub Le livre de la jungle : chargé seulement sur la page jungle-book
    gtm: "GTM-WSRC2LNP"             // conteneur Google Tag Manager (chargé seulement après accord)
  };
  var CLE = "sp-cookies", DUREE = 182 * 24 * 3600 * 1000;
  var actif = !!(CONFIG.ga4 || CONFIG.pixelMeta || CONFIG.gtm);

  function lire() { try { var c = JSON.parse(localStorage.getItem(CLE) || "null"); return c && Date.now() - c.t < DUREE ? c : null; } catch (e) { return null; } }
  function ecrire(ok) { try { localStorage.setItem(CLE, JSON.stringify({ ok: ok, t: Date.now() })); } catch (e) {} }

  function charger() {
    if (CONFIG.ga4) {
      var s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + CONFIG.ga4; document.head.appendChild(s);
      window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
      gtag("js", new Date()); gtag("config", CONFIG.ga4);
      if (CONFIG.ga4Ancien) gtag("config", CONFIG.ga4Ancien);
    }
    if (CONFIG.gtm) {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ "gtm.start": new Date().getTime(), event: "gtm.js" });
      var g = document.createElement("script"); g.async = true; g.src = "https://www.googletagmanager.com/gtm.js?id=" + CONFIG.gtm; document.head.appendChild(g);
    }
    if (CONFIG.pixelMeta) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
      fbq("init", CONFIG.pixelMeta); if (CONFIG.pixelMetaSarahProd) fbq("init", CONFIG.pixelMetaSarahProd);
      if (CONFIG.pixelMetaLDJ && /\/spectacle\/jungle-book/.test(location.pathname)) fbq("init", CONFIG.pixelMetaLDJ);
      fbq("track", "PageView");
    }
  }

  function bandeau() {
    if (document.getElementById("sp-cookies")) return;
    var d = document.createElement("div"); d.id = "sp-cookies"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Cookies");
    d.innerHTML = '<p>Nous utilisons des cookies de mesure d\'audience et de publicité pour savoir comment le site est utilisé et mesurer nos campagnes. Vous pouvez accepter ou refuser. <a href="/confidentialite#cookies">En savoir plus</a></p>' +
      '<div><button type="button" data-c="0">Tout refuser</button><button type="button" data-c="1">Tout accepter</button></div>';
    var st = document.createElement("style");
    st.textContent = "#sp-cookies{position:fixed;left:12px;right:12px;bottom:12px;z-index:999;max-width:640px;margin:0 auto;background:#0B0B0C;color:#EDEDEB;padding:16px 18px;display:flex;gap:14px;align-items:center;flex-wrap:wrap;font:400 14px/1.5 'Rethink Sans Variable',system-ui,sans-serif;box-shadow:0 12px 36px rgba(0,0,0,.35)}#sp-cookies p{margin:0;flex:1 1 300px}#sp-cookies a{color:inherit;text-decoration:underline;text-underline-offset:3px}#sp-cookies div{display:flex;gap:8px}#sp-cookies button{font:inherit;font-weight:600;padding:10px 16px;border:1px solid rgba(237,237,235,.45);cursor:pointer;background:none;color:inherit}#sp-cookies button[data-c='1']{background:#EDEDEB;color:#0B0B0C;border-color:#EDEDEB}#sp-cookies button:focus-visible{outline:2px solid #EDEDEB;outline-offset:2px}";
    document.head.appendChild(st); document.body.appendChild(d);
    d.addEventListener("click", function (e) {
      var c = e.target.getAttribute && e.target.getAttribute("data-c"); if (c === null) return;
      ecrire(c === "1"); d.remove(); if (c === "1") charger();
    });
  }

  /* Clic sur « Acheter un billet » : mesuré dans GA4 (clic_billetterie) et Meta (InitiateCheckout), seulement après accord. */
  var BILLETTERIES = /ticketmaster|leclercbilletterie|francebillet|fnacspectacles|utick|trium\.fr|seetickets|billetreduc|billetweb/i;
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]"); if (!a || !BILLETTERIES.test(a.href)) return;
    var lieu = a.querySelector(".lieu");
    var ville = a.getAttribute("data-ville") || (lieu && lieu.firstChild ? lieu.firstChild.textContent.trim() : "");
    var m = location.pathname.match(/\/spectacle\/([^\/?#.]+)/);
    var spectacle = a.getAttribute("data-s") || (m ? m[1] : "");
    var site = a.hostname.replace(/^www\./, "");
    if (window.gtag) gtag("event", "clic_billetterie", { spectacle: spectacle, ville: ville, billetterie: site, transport_type: "beacon" });
    if (window.fbq) fbq("track", "InitiateCheckout", { content_name: spectacle, content_category: ville });
    if (CONFIG.gtm && window.dataLayer && !interne) dataLayer.push({ event: "clic_billetterie", spectacle: spectacle, ville: ville, billetterie: site });
    /* Vercel Web Analytics : sans cookie, donc compté même si le bandeau est refusé ou ignoré. */
    if (window.va && !interne) {
      var slug = function (t) { return (t || "inconnu").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "inconnu"; };
      var chemin = "/clic-billetterie/" + slug(spectacle) + "/" + slug(ville) + "/" + slug(source);
      va("event", { name: "clic_billetterie", data: { spectacle: spectacle, ville: ville, source: source, billetterie: site } });
      va("pageview", { route: "/clic-billetterie/[spectacle]/[ville]/[source]", path: chemin });
    }
  }, true);

  /* Vercel Web Analytics (sans cookie, aucune donnée personnelle) : chargé pour tous les visiteurs, sauf l'équipe en mode interne.
     Source de la visite (utm_source) gardée le temps de la session pour l'attribuer au clic billetterie. */
  var source = "direct";
  try {
    var u = new URLSearchParams(location.search).get("utm_source");
    if (u) sessionStorage.setItem("sp-source", u);
    source = sessionStorage.getItem("sp-source") || (document.referrer && document.referrer.indexOf(location.hostname) < 0 ? "referent" : "direct");
  } catch (e) {}
  (function () {
    var interneVa = false; try { interneVa = localStorage.getItem("sp-interne") === "1"; } catch (e) {}
    if (interneVa) return;
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    var sc = document.createElement("script"); sc.defer = true; sc.src = "/_vercel/insights/script.js"; document.head.appendChild(sc);
  })();

  window.spCookies = { ouvrir: function () { if (actif) bandeau(); else location.href = "/confidentialite#cookies"; } };

  /* Visites de l'équipe exclues des statistiques : ouvrir une fois sarahprod.com/?interne=1 sur chaque navigateur
     (téléphone, ordinateur). Ce navigateur n'envoie alors plus rien à GA4 ni à Meta. ?interne=0 pour annuler. */
  var p = new URLSearchParams(location.search).get("interne");
  try { if (p === "1") localStorage.setItem("sp-interne", "1"); if (p === "0") localStorage.removeItem("sp-interne"); } catch (e) {}
  var interne = false; try { interne = localStorage.getItem("sp-interne") === "1"; } catch (e) {}
  if (p === "1" || p === "0") {
    var avis = function () {
      var t = document.createElement("div"); t.textContent = p === "1" ? "Mode interne activé : vos visites ne sont plus comptées dans les statistiques." : "Mode interne désactivé.";
      t.style.cssText = "position:fixed;left:16px;right:16px;bottom:16px;z-index:1000;max-width:560px;margin:0 auto;background:#FCDE02;color:#0B0726;padding:14px 18px;font:700 15px/1.4 'Source Sans 3',system-ui,sans-serif;text-align:center";
      document.body.appendChild(t); setTimeout(function () { t.remove(); }, 5000);
    };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", avis); else avis();
  }
  if (interne) { window.gtag = window.fbq = undefined; return; }
  if (!actif) return;
  var choix = lire();
  if (choix && choix.ok) charger();
  else if (!choix) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bandeau); else bandeau(); }
})();
