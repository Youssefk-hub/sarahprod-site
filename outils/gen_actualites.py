#!/usr/bin/env python3
"""Génère la rubrique Actualités : /actualites et une page par article.

Lancer depuis la racine du dépôt : python3 outils/gen_actualites.py
Pour ajouter un article : ajouter une entrée en tête de ARTICLES, relancer, vérifier avec git diff.
Règle : chaque fait vient de la prod ou d'une page officielle, et l'article liste ses sources.
"""
import html, json, os

SITE = "https://sarahprod.com"
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INSTA_SVG = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5" '
             'fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.3" fill="none" stroke="currentColor" stroke-width="2"/>'
             '<circle cx="17.4" cy="6.6" r="1.3" fill="currentColor"/></svg>')

BILLETREDUC = "https://www.billetreduc.com/v2/purchasetunnel#/ShowSelection?eventId=406893"
TM = "https://www.ticketmaster.fr/fr/manifestation/flashdance-the-musical-billet/idmanif/"

ARTICLES = [
 dict(
  slug="livre-de-la-jungle-repetitions-apollo-theatre",
  spectacle="jungle-book", spectacle_nom="Le Livre de la Jungle le Musical",
  date="2026-12-17", date_fr="17 décembre 2026",
  titre="Le Livre de la Jungle : la troupe en répétition avant l'Apollo Théâtre",
  seo_title="Le Livre de la Jungle le Musical : les répétitions avant l'Apollo Théâtre | Sarah Prod",
  seo_desc="Baloo, Kaa et toute la troupe en répétition avant les 18 séances à 14h à l'Apollo Théâtre, à Paris, du 19 décembre 2026 au 21 février 2027.",
  tag="Coulisses", chapo="Avant le lever de rideau du 19 décembre à l'Apollo Théâtre, la troupe du Livre de la Jungle le Musical répète. Baloo a déjà son costume, Kaa s'enroule autour des épaules, et les sauts partent dans tous les sens.",
  image="/images/actualites/ldj-repetition-danse.jpg",
  corps=[
   ("p", "En salle de répétition, sans décor ni lumières, tout repose sur le corps et le rythme. Les photos partagées par le compte Instagram du spectacle montrent ce travail : les scènes de groupe se calent au millimètre, les marionnettes et les costumes entrent en jeu, et chaque saut se répète jusqu'à tomber juste."),
   ("img", "/images/actualites/ldj-repetition-baloo.jpg", "Une comédienne et Baloo en costume, mains sur les yeux, en salle de répétition", "Baloo est déjà en costume."),
   ("h2", "Ce qui attend les familles"),
   ("p", "L'aventure magique de Mowgli prend vie dans un spectacle féerique pour toute la famille : décors luxuriants, costumes et mise en scène transportent petits et grands au cœur de la jungle. L'âge conseillé est de 6 à 12 ans, tout public."),
   ("img", "/images/actualites/ldj-repetition-kaa.jpg", "Deux comédiennes en répétition, l'une porte le serpent Kaa sur les épaules", "Kaa, le serpent, s'invite dans la danse."),
   ("h2", "18 séances à 14h à Paris"),
   ("p", "Le spectacle se joue à l'Apollo Théâtre, 18 rue du Faubourg du Temple, Paris 11e, toujours à 14h : pendant les vacances de Noël, du 19 décembre 2026 au 2 janvier 2027, puis en février, du 6 au 21 février 2027."),
   ("dates", [("Sam. 19 déc.", "Mar. 22 déc.", "Mer. 23 déc.", "Jeu. 24 déc.", "Sam. 26 déc.", "Lun. 28 déc.", "Mar. 29 déc.", "Mer. 30 déc.", "Jeu. 31 déc.", "Sam. 2 janv."),
              ("Sam. 6 févr.", "Dim. 7 févr.", "Lun. 8 févr.", "Sam. 13 févr.", "Dim. 14 févr.", "Lun. 15 févr.", "Sam. 20 févr.", "Dim. 21 févr.")]),
   ("p", "Les spectateurs l'ont noté 10/10 sur BilletRéduc (33 avis au 4 décembre 2026). Après Paris, le spectacle part en tournée du 31 octobre au 21 novembre 2027 : Barbières, Hem, Péronne, Valenciennes, Évry et Hyères."),
   ("img", "/images/actualites/ldj-repetition-scene.jpg", "Quatre comédiens répètent une scène autour d'un panier de fruits", "Une scène de groupe se met en place."),
  ],
  cta=dict(titre="Une sortie en famille au cœur de la jungle", texte="18 séances à 14h à l'Apollo Théâtre, à Paris, jusqu'au 21 février 2027.",
           bouton="Réserver ma place", lien=BILLETREDUC, insta="https://www.instagram.com/lelivre.apollotheatre/", insta_nom="@lelivre.apollotheatre"),
  credit="Photos : répétitions, compte Instagram officiel @lelivre.apollotheatre.",
  sources=[("Billetterie officielle BilletRéduc, séances et avis", BILLETREDUC),
           ("Compte Instagram officiel du spectacle, photos des répétitions", "https://www.instagram.com/lelivre.apollotheatre/"),
           ("Page du spectacle sur sarahprod.com, dates, lieu et âge conseillé", SITE + "/spectacle/jungle-book")],
 ),
 dict(
  slug="flashdance-the-musical-retour-tournee-2027",
  spectacle="flashdance", spectacle_nom="Flashdance The Musical",
  date="2026-12-17", date_fr="17 décembre 2026",
  titre="Flashdance The Musical repart en tournée : premier rendez-vous le 29 janvier à Évry",
  seo_title="Flashdance The Musical 2027 : la tournée reprend le 29 janvier à Évry | Sarah Prod",
  seo_desc="Flashdance The Musical revient sur scène : 32 représentations de janvier à avril 2027, 16 artistes sur scène, première date le 29 janvier à L'Agora d'Évry. Places dès 35 €.",
  tag="Tournée 2027", chapo="Plus que quelques semaines avant que l'aciérie de Pittsburgh se rallume. Flashdance The Musical reprend la route le vendredi 29 janvier 2027 à L'Agora d'Évry, pour 32 représentations jusqu'à fin avril.",
  image="/images/flashdance/photo-03.jpg",
  corps=[
   ("p", "Le spectacle raconte l'histoire d'Alex, ouvrière dans une aciérie de Pittsburgh le jour et danseuse dans un bar la nuit, qui rêve de devenir une star de la danse. Quand une romance avec son patron menace de compliquer ses ambitions, elle apprend la signification de l'amour et se sert de son talent pour réaliser son rêve."),
   ("img", "/images/flashdance/photo-02.jpg", "Alex danse seule sur une chaise, dans un rond de lumière", "La scène de la chaise."),
   ("h2", "Les tubes des années 80 sur scène"),
   ("p", "16 artistes sur scène font danser la salle sur les plus grands titres dance des années 80 : « What a Feeling », « Maniac », « Gloria », « Manhunt », « I Love Rock & Roll »… Carla Dona joue Alex, Mickaël Alkemia joue Nick Hurley, dans une mise en scène de Philippe Hersen."),
   ("img", "/images/flashdance/photo-01.jpg", "La troupe en bleu de travail pose dans le décor de l'aciérie", "La troupe dans le décor de l'aciérie."),
   ("h2", "Les premières dates"),
   ("p", "La tournée passe par 32 représentations de janvier à avril 2027, de la Salle Pleyel à Lyon, Marseille et Bordeaux. Voici les premières villes, chaque bouton ouvre la billetterie de la date."),
   ("billets", [("Ven. 29 janv. 2027", "Évry", "L'Agora", TM + "657565"),
                ("Dim. 31 janv. 2027", "Clermont-Ferrand", "Zénith", TM + "643705"),
                ("Ven. 5 févr. 2027", "Toulon", "Zénith", TM + "643064"),
                ("Sam. 6 févr. 2027", "Montpellier", "Zénith", TM + "642824")]),
   ("p", "Places à partir de 35 € (hors frais de location). Toutes les autres villes sont sur la page du spectacle."),
   ("img", "/images/flashdance/photo-07.jpg", "La troupe danse dans une lumière rose et violette", "Le final dans les lumières roses."),
  ],
  cta=dict(titre="Choisissez votre ville", texte="32 représentations de janvier à avril 2027, dans toute la France.",
           bouton="Voir toutes les dates", lien="/spectacle/flashdance#dates", insta=None, insta_nom=None),
  credit="Photos : Flashdance The Musical, issues de la page du spectacle sur sarahprod.com.",
  sources=[("Page du spectacle sur sarahprod.com, dates, troupe, mise en scène et tarifs", SITE + "/spectacle/flashdance"),
           ("Billetterie officielle Ticketmaster, Évry le 29 janvier 2027", TM + "657565")],
 ),
]

E = html.escape


def tete(titre, desc, url, image, extra_ld):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<title>{E(titre)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Sarah Prod">
<meta property="og:title" content="{E(titre)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
{extra_ld}
<link rel="preload" href="/fonts/antonio-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/fonts.css">
<link rel="stylesheet" href="/css/spectacle.css">
<link rel="stylesheet" href="/css/actualites.css">
<script src="/js/cookies.js" defer></script>
<script src="/js/menu.js" defer></script>
</head>
<body>
"""


def nav(fil):
    return f"""<section class="page-hero g"><div class="c">
    <header class="nav">
      <a class="logo" href="/" aria-label="Sarah Prod, accueil"><img src="/images/commun/logo-clair.png" alt="Sarah Prod"></a>
      <nav class="menu" aria-label="Navigation principale">
        <a href="/#spectacles">Spectacles</a>
        <a href="/#dates">Dates</a>
        <a href="/actualites" aria-current="page">Actualités</a>
        <a href="/qui-sommes-nous">Qui sommes-nous</a>
        <a href="/contact">Contact</a>
        <a class="pro" href="/programmateurs">Programmateurs</a>
      </nav>
    </header>
    <div class="fil">{fil}</div>
"""


PIED = """<footer class="g">
  <div class="c">
    <img src="/images/commun/logo-clair.png" alt="Sarah Prod">
    <nav aria-label="Pied de page"><a href="/#spectacles">Spectacles</a><a href="/#dates">Dates</a><a href="/actualites">Actualités</a><a href="/programmateurs">Programmateurs</a><a href="/#historique">Notre historique</a><a href="/qui-sommes-nous">Qui sommes-nous</a><a href="/contact">Contact</a><a href="/mentions-legales">Mentions légales</a><a href="/confidentialite">Confidentialité</a></nav>
  </div>
</footer>
</body>
</html>
"""


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def bloc(b):
    k = b[0]
    if k == "p":
        return f"<p>{E(b[1])}</p>"
    if k == "h2":
        return f"<h2>{E(b[1])}</h2>"
    if k == "img":
        return f'<figure><img src="{b[1]}" alt="{E(b[2])}" loading="lazy" decoding="async"><figcaption>{E(b[3])}</figcaption></figure>'
    if k == "dates":
        lignes = "".join(f'<li><b>{"Vacances de Noël" if i == 0 else "Février"}</b>{" · ".join(E(x) for x in groupe)}</li>' for i, groupe in enumerate(b[1]))
        return f'<ul class="seances">{lignes}</ul>'
    if k == "billets":
        return '<div class="billets">' + "".join(
            f'<a href="{u}" target="_blank" rel="noopener" data-ville="{E(v)}"><span class="j">{E(d)}</span><span class="v">{E(v)}<small>{E(s)}</small></span><span class="acheter">Acheter un billet</span></a>'
            for d, v, s, u in b[1]) + '</div>'
    raise ValueError(k)


def cta(c):
    ext = ' target="_blank" rel="noopener"' if c["lien"].startswith("http") else ""
    insta = (f'<a class="insta" href="{c["insta"]}" target="_blank" rel="noopener">{INSTA_SVG}<span>Retrouvez-nous sur Instagram<small>{E(c["insta_nom"])}</small></span></a>'
             if c.get("insta") else "")
    return f"""<aside class="cta">
      <p class="cta-t">{E(c["titre"])}</p>
      <p>{E(c["texte"])}</p>
      <div class="cta-b"><a class="btn jaune" href="{c["lien"]}"{ext}>{E(c["bouton"])}</a>{insta}</div>
    </aside>"""


def article(a):
    url = f"{SITE}/actualites/{a['slug']}"
    ldj = [ld({"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titre"], "description": a["seo_desc"],
               "datePublished": a["date"], "dateModified": a["date"], "image": [SITE + a["image"]], "mainEntityOfPage": url,
               "about": {"@type": "CreativeWork", "name": a["spectacle_nom"], "url": f"{SITE}/spectacle/{a['spectacle']}"},
               "author": {"@type": "Organization", "name": "Sarah Productions", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "Sarah Productions", "logo": {"@type": "ImageObject", "url": SITE + "/images/accueil/logo.png"}}}),
           ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
               {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
               {"@type": "ListItem", "position": 2, "name": "Actualités", "item": SITE + "/actualites"},
               {"@type": "ListItem", "position": 3, "name": a["titre"], "item": url}]})]
    corps = "\n      ".join(bloc(b) for b in a["corps"])
    sources = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t)}</a></li>' for t, u in a["sources"])
    return (tete(a["seo_title"], a["seo_desc"], url, a["image"], "\n".join(ldj))
            + nav(f'<a href="/">Accueil</a> / <a href="/actualites">Actualités</a> / {E(a["spectacle_nom"])}')
            + f"""    <p class="kicker"><span>{E(a["tag"])}</span><a href="/spectacle/{a["spectacle"]}">{E(a["spectacle_nom"])}</a></p>
    <h1 class="art-titre">{E(a["titre"])}</h1>
    <p class="chapo">{E(a["chapo"])}</p>
    <p class="publie">Publié le <time datetime="{a["date"]}">{a["date_fr"]}</time> par Sarah Prod</p>
</div></section>
<article class="art g"><div class="c">
    <figure class="une"><img src="{a["image"]}" alt="" fetchpriority="high"></figure>
    <div class="art-corps">
      {corps}
      {cta(a["cta"])}
      <p class="art-credit">{E(a["credit"])}</p>
      <section class="sources" aria-label="Sources">
        <p class="sources-t">Sources</p>
        <ul>{sources}</ul>
      </section>
    </div>
</div></article>
""" + PIED)


def liste():
    url = SITE + "/actualites"
    desc = "Coulisses, répétitions et retours en tournée : les actualités des spectacles Sarah Prod, comédies musicales, concerts hommage et spectacles familiaux."
    cartes = "".join(f"""
      <a class="carte" href="/actualites/{a["slug"]}">
        <img src="{a["image"]}" alt="" loading="lazy" decoding="async">
        <span class="kicker"><span>{E(a["tag"])}</span>{E(a["spectacle_nom"])}</span>
        <b>{E(a["titre"])}</b>
        <time datetime="{a["date"]}">{a["date_fr"]}</time>
      </a>""" for a in ARTICLES)
    ldl = ld({"@context": "https://schema.org", "@type": "Blog", "name": "Actualités Sarah Prod", "url": url,
              "publisher": {"@type": "Organization", "name": "Sarah Productions", "url": SITE + "/"},
              "blogPost": [{"@type": "BlogPosting", "headline": a["titre"], "url": f"{url}/{a['slug']}", "datePublished": a["date"]} for a in ARTICLES]})
    return (tete("Actualités des spectacles : coulisses et tournées | Sarah Prod", desc, url, ARTICLES[0]["image"], ldl)
            + nav('<a href="/">Accueil</a> / Actualités')
            + f"""    <h1>Actualités<span>Coulisses et tournées</span></h1>
    <p class="chapo">Répétitions, retours en tournée, nouvelles villes : ce qui se passe avant le lever de rideau.</p>
</div></section>
<section class="actu-liste g"><div class="c">
    <div class="cartes">{cartes}
    </div>
</div></section>
""" + PIED)


def main():
    os.makedirs(os.path.join(RACINE, "actualites"), exist_ok=True)
    with open(os.path.join(RACINE, "actualites.html"), "w", encoding="utf-8") as f:
        f.write(liste())
    for a in ARTICLES:
        with open(os.path.join(RACINE, "actualites", a["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(article(a))
    print(len(ARTICLES), "articles écrits")


if __name__ == "__main__":
    main()
