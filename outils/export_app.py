"""Exporte les données du générateur (outils/gen_spectacles.py) pour le site : app/src/data.json et app/src/extra.json.
Lancé par outils/build_site.py juste après le générateur ; rien n'est saisi à la main ici."""
import json, os, re, html, runpy, sys, io, contextlib

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def txt(x):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(x))).strip()

def px(texte):
    """« 49 € » ou « dès 39 € » -> {n, des}"""
    m = re.search(r"(\d+(?:[.,]\d+)?)", texte or "")
    return {"n": float(m.group(1).replace(",", ".")), "des": "dès" in texte.lower()} if m else None

def exporter(g):
    S, CSV = g["SPECTACLES"], g["CSV_INFO"]
    data, faq, photos = [], {}, {}
    for slug, s in S.items():
        dates = []
        for d, ville, salle, pays in ([] if s.get("bientot") else s["dates"]):
            j, m, a = d.split("/")
            info = CSV.get((d, ville), {})
            h = (info.get("Heure") or "").strip()
            h = "" if not h or "confirmer" in h else h.replace("à ", "")
            lien = g["lien_de"](slug, ville, salle)
            # « Casino · 14h30 » : la salle d'un côté, l'heure de l'autre
            base, _, suite = (salle or "").partition(" · ")
            if re.fullmatch(r"\d{1,2}h\d{0,2}", suite.strip()): h = suite.strip()
            salle_aff = "" if base.strip().lower() == "salle à confirmer" else base.strip()
            p = g["prix_de"](slug, ville)
            prix = px(p[0]) if p else (px(s["prix"]) | {"des": True} if s.get("prix") else None)
            dates.append({"iso": f"20{a}-{m}-{j}", "ville": ville, "salle": salle_aff or (info.get("Salle") or "").strip(), "h": h, "pays": pays,
                          "lien": lien, "exact": bool(g["LIENS"].get((slug, ville, salle)) or g["LIENS"].get((slug, ville))),
                          "bientot": g["note_de"](slug, ville), **({"px": prix} if prix else {})})
        fiche = [[k, v] for k, v in s.get("fiche", []) if v != g["AC"] and "À compléter" not in v]
        data.append({"id": slug, "titre": s["titre"], "genre": s["cat"], "texte": s.get("texte", []), "fiche": fiche, "dates": dates})
        h_, _ = g["faq"](slug, s)
        faq[slug] = [[txt(q), txt(r)] for q, r in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", h_, re.S)]
    # photos : celles de la galerie « En images » de la page générée
    for slug in S:
        f = os.path.join(RACINE, "spectacle", slug + ".html")
        page = open(f, encoding="utf-8").read() if os.path.exists(f) else ""
        gal = re.search(r'id="photos">(.*?)</div>', page, re.S)
        photos[slug] = [[src, html.unescape(alt)] for src, alt in re.findall(r'<img src="([^"]+)" alt="([^"]*)"', gal.group(1))] if gal else []
    # ordre des spectacles : celui de TOUS (accueil d'origine)
    ordre = [t[0] for t in g["TOUS"]]
    data.sort(key=lambda x: ordre.index(x["id"]) if x["id"] in ordre else 99)
    json.dump(data, open(os.path.join(RACINE, "app", "src", "data.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({"faq": faq, "photos": photos}, open(os.path.join(RACINE, "app", "src", "extra.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("données exportées :", len(data), "spectacles,", sum(len(x["dates"]) for x in data), "dates")
