"""Construit tout sarahprod.com.

  python3 outils/build_site.py

1. lance le générateur (outils/gen_spectacles.py) : dates, liens, prix, questions fréquentes, llms.txt, balises SEO des pages spectacle ;
2. exporte ses données pour le site (app/src/data.json, app/src/extra.json) ;
3. compile le site (dossier app/, React) dans /n/ ;
4. écrit chaque page en vrai HTML (lisible par Google et les IA sans JavaScript) : le contenu affiché par le site
   est capturé dans un navigateur sans écran, puis placé sous les balises <head> de la page (titre, description, données structurées).

Il faut Node (npm install une fois dans app/) et Playwright pour Python (pip install playwright && playwright install chromium)."""
import contextlib, datetime, functools, glob, html, http.server, io, json, os, re, runpy, shutil, socketserver, subprocess, sys, threading

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RACINE, "outils"))
os.chdir(RACINE)
MAIL_ANCIEN, MAIL = "infosarahproductions@gmail.com", "info@sarahprod.com"

# 1 et 2 : générateur puis export
sys.argv = ["gen_spectacles.py", RACINE]
with contextlib.redirect_stdout(io.StringIO()):
    G = runpy.run_path(os.path.join(RACINE, "outils", "gen_spectacles.py"))
import export_app
export_app.exporter(G)

# 3 : compilation
shutil.rmtree(os.path.join(RACINE, "n", "assets"), ignore_errors=True)
subprocess.run(["npx", "vite", "build"], cwd=os.path.join(RACINE, "app"), check=True, stdout=subprocess.DEVNULL)
appli = open(os.path.join(RACINE, "n", "index.html"), encoding="utf-8").read()
ASSETS = "\n".join(re.findall(r'<(?:script type="module"[^>]*></script>|link rel="(?:stylesheet|modulepreload)"[^>]*>)', appli))

ARTICLES = json.load(open(os.path.join(RACINE, "donnees", "articles.json"), encoding="utf-8"))
SITE = "https://sarahprod.com"
NOUVELLES = {  # pages qui n'existaient pas sur l'ancien site : leurs balises
    "dates": ("Prochaines dates : comédies musicales et concerts hommage en tournée | Sarah Prod",
              "Toutes les prochaines dates des spectacles Sarah Prod : Flashdance, Dirty Dancing, Le Livre de la Jungle, Générations Connemara, Grease, Mama Mia. Ville, salle, prix et billetterie officielle."),
    "alertes": ("Une date près de chez vous ? Être prévenu des spectacles | Sarah Prod",
                "Laissez votre ville et votre email : Sarah Prod vous écrit uniquement quand un spectacle passe près de chez vous."),
}
ROUTES = [("/", "index.html"), ("/dates", "dates.html"), ("/alertes", "alertes.html"), ("/actualites", "actualites.html"),
          ("/programmateurs", "programmateurs.html"), ("/qui-sommes-nous", "qui-sommes-nous.html"), ("/contact", "contact.html"),
          ("/mentions-legales", "mentions-legales.html"), ("/confidentialite", "confidentialite.html")]
ROUTES += [(f"/actualites/{a['slug']}", f"actualites/{a['slug']}.html") for a in ARTICLES]
ROUTES += [(f"/spectacle/{s}", f"spectacle/{s}.html") for s in G["SPECTACLES"]]

GARDER = re.compile(r'<meta\b[^>]*>|<title>.*?</title>|<link\b[^>]*rel="(?:canonical|icon|apple-touch-icon|manifest|alternate|shortcut icon)"[^>]*>|'
                    r'<script type="application/ld\+json">.*?</script>|<script\b[^>]*src="[^"]*(?:cookies\.js|_vercel)[^"]*"[^>]*></script>', re.S)

AVANT_REFONTE = "51d54c2^"  # dernier état de l'ancien site, source des balises SEO perdues

def tete(fichier, route):
    """balises SEO de la page (celles de l'ancien site ou du générateur), sans ses styles ni ses scripts d'affichage.
    Si une construction précédente les a perdues (pas de <title>), on les reprend dans l'ancien site (git, avant la refonte)."""
    gardees = ""
    if os.path.exists(fichier):
        h = open(fichier, encoding="utf-8").read()
        m = re.search(r"<head([^>]*)>(.*?)</head>", h, re.S)
        if m and "data-sp-tete" in m.group(1):
            gardees = re.search(r"<!--seo-->(.*?)<!--/seo-->", m.group(2), re.S).group(1).strip()
        elif m:
            gardees = "\n".join(x for x in GARDER.findall(m.group(2)) if 'charset' not in x and 'name="viewport"' not in x)
    if "<title>" not in gardees:
        try:
            ancien = subprocess.run(["git", "show", f"{AVANT_REFONTE}:{fichier}"], capture_output=True, text=True, check=True).stdout
            m = re.search(r"<head[^>]*>(.*?)</head>", ancien, re.S)
            gardees = "\n".join(x for x in GARDER.findall(m.group(1) if m else "") if 'charset' not in x and 'name="viewport"' not in x)
        except subprocess.CalledProcessError:
            gardees = ""
    if "<title>" not in gardees and route.strip("/") in NOUVELLES:
        t, d = NOUVELLES[route.strip("/")]
        gardees = (f'<title>{html.escape(t)}</title>\n<meta name="description" content="{html.escape(d)}">\n'
                   f'<link rel="canonical" href="{SITE}{route}">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
                   f'<meta property="og:title" content="{html.escape(t)}">\n<meta property="og:description" content="{html.escape(d)}">\n'
                   f'<meta property="og:url" content="{SITE}{route}">\n<meta property="og:image" content="{SITE}/images/accueil/scene.jpg">\n<script src="/js/cookies.js" defer></script>')
    if "cookies.js" not in gardees:
        gardees += '\n<script src="/js/cookies.js" defer></script>'
    # tournée annoncée en France et en Belgique uniquement ; pas de chiffres figés de l'ancien site
    gardees = gardees.replace("en France, en Belgique et en Suisse", "en France et en Belgique")
    return gardees.replace(MAIL_ANCIEN, MAIL)

# 4 : capture de chaque page
class Muet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Serveur(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass  # vidéos coupées en cours de chargement : sans importance
serveur = Serveur(("127.0.0.1", 0), functools.partial(Muet, directory=RACINE))
threading.Thread(target=serveur.serve_forever, daemon=True).start()
port = serveur.server_address[1]

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    nav = p.chromium.launch()
    ctx = nav.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
    for route, fichier in ROUTES:
        page = ctx.new_page()
        page.add_init_script(f"window.__ROUTE__ = {json.dumps(route)}; window.__CAPTURE__ = true;")
        page.goto(f"http://127.0.0.1:{port}/n/index.html", wait_until="networkidle")
        page.wait_for_timeout(500)
        corps = page.evaluate("document.getElementById('root').innerHTML")
        page.close()
        h = (f'<!doctype html>\n<html lang="fr">\n<head data-sp-tete>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             f'<!--seo-->\n{tete(fichier, route)}\n<!--/seo-->\n'
             "<script>try{if(localStorage.getItem('fond')==='blanc')document.documentElement.classList.add('blanc')}catch(e){}</script>\n"
             f"{ASSETS}\n</head>\n<body>\n<div id=\"root\">{corps}</div>\n</body>\n</html>\n")
        os.makedirs(os.path.dirname(os.path.join(RACINE, fichier)) or RACINE, exist_ok=True)
        open(os.path.join(RACINE, fichier), "w", encoding="utf-8").write(h)
        print("page", route)
    nav.close()
serveur.shutdown()

# sitemap : nouvelles pages et date du jour
sm_p = os.path.join(RACINE, "sitemap.xml"); sm = open(sm_p, encoding="utf-8").read()
auj = datetime.date.today().isoformat()
for route in ("/dates", "/alertes"):
    if f"<loc>{SITE}{route}</loc>" not in sm:
        sm = sm.replace("</urlset>", f"  <url><loc>{SITE}{route}</loc><lastmod>{auj}</lastmod></url>\n</urlset>")
sm = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{auj}</lastmod>", sm)
open(sm_p, "w", encoding="utf-8").write(sm)
print("terminé :", len(ROUTES), "pages")
