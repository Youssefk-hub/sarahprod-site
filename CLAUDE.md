# Site sarahprod.com : consignes pour Claude

Site statique hébergé sur Vercel. Chaque push sur la branche `main` met le site en ligne automatiquement en 1 à 2 minutes.
Depuis la refonte (décembre 2026), le design du site est une appli React dans `app/`, compilée dans `/n/`, et chaque page est écrite en vrai HTML par `outils/build_site.py` (lisible par Google et les IA sans JavaScript). Il faut Node (`npm install` dans `app/`) et Playwright pour Python.

## Où se trouve quoi

- `app/src/App.tsx` : tout le design et les textes des pages (accueil, dates, spectacles, actualités, qui sommes-nous, programmateurs, contact, mentions légales, confidentialité, alertes).
- `donnees/articles.json` : les articles d'actualité (titre, chapo, date, image, corps HTML, sources).
- Toutes les pages `.html` (accueil, `spectacle/*.html`, `actualites/*.html`, contact…) sont générées par `outils/build_site.py` : ne pas les modifier à la main, leurs balises `<head>` (titre, description, données structurées) sont gardées d'une construction à l'autre.
- `outils/gen_spectacles.py` : le générateur. Il contient les textes des spectacles, leurs dates (`SPECTACLES[...]["dates"]`) et les liens de billetterie (`LIENS` pour un lien propre à une date, `BILLETTERIE` pour le lien par spectacle). Il écrit aussi les questions fréquentes de chaque page (données FAQPage), `llms.txt` et `llms-full.txt` : relancer le générateur suffit à les garder à jour.
- `donnees/dates-horaires.csv` : heures et pays des représentations.
- `images/`, `videos/`, `css/`, `js/` : ressources. `js/cookies.js` porte GA4, le pixel Meta et la mesure des clics « Acheter un billet ».
- `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt` : référencement Google, Bing et IA. Le fichier `<clé>.txt` à la racine est la clé IndexNow (Bing), ne pas le supprimer.

## Modifier une date, un lien ou un texte de spectacle

1. Modifier `outils/gen_spectacles.py`.
2. Lancer `python3 outils/build_site.py` depuis la racine du dépôt : il lance le générateur, exporte ses données vers l'appli, compile et réécrit toutes les pages.
3. Vérifier avec `git diff` que seul ce qui était demandé a changé.
4. Commit, puis push sur `main`.

Les textes des autres pages se modifient dans `app/src/App.tsx`, puis on relance `python3 outils/build_site.py`. Email de contact du site : info@sarahprod.com.

## Règles à respecter

- Billetterie : aucun lien Weezevent. Chaque date renvoie vers le site de vente officiel (Ticketmaster, Leclerc Billetterie, France Billet, Fnac, billetterie de la salle).
- Pas de mention interne visible sur le site (« À compléter », « À brancher », notes de travail).
- Ne rien inventer : dates, salles, prix, distributions et chiffres viennent de la prod.
- Garder la direction artistique de la refonte : fond noir par défaut (bouton « Fond blanc »), chaque spectacle prend les couleurs de son affiche, police Rethink Sans.
- Pubs Meta : lien d'arrivée `https://sarahprod.com/spectacle/<spectacle>?ville=<ville>&utm_source=meta&utm_medium=paid_social&utm_campaign=<campagne>&utm_content=<ville>`. Le paramètre `ville` fait descendre la page sur la date et affiche la barre « Acheter un billet ».
- Mettre à jour la date `<lastmod>` du sitemap quand une page change beaucoup.
