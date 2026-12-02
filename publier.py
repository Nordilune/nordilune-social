"""Publie le post et la story Instagram du jour (API officielle Instagram, connexion Instagram).

Variables d'environnement (secrets GitHub) :
  IG_TOKEN    jeton d'accès Instagram (longue durée, 60 jours)
  IG_USER_ID  identifiant du compte @nordilune (facultatif : « me » par défaut)
  BASE_URL    adresse publique du dossier, ex. https://raw.githubusercontent.com/<compte>/nordilune-social/main/
Options :
  --date AAAA-MM-JJ   publier un autre jour que aujourd'hui (rattrapage)
  --essai             n'envoie rien, affiche ce qui serait publié
"""
import argparse, datetime, json, os, sys, time, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

API = "https://graph.instagram.com/v25.0"

def appel(chemin, **params):
    params["access_token"] = os.environ["IG_TOKEN"]
    data = urllib.parse.urlencode(params).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{API}/{chemin}", data=data), timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Erreur Instagram sur {chemin} : {e.read().decode()}")

def attendre_pret(conteneur):
    for _ in range(30):
        q = urllib.parse.urlencode({"fields": "status_code", "access_token": os.environ["IG_TOKEN"]})
        with urllib.request.urlopen(f"{API}/{conteneur}?{q}", timeout=60) as r:
            s = json.load(r).get("status_code")
        if s == "FINISHED": return
        if s == "ERROR": sys.exit(f"Instagram refuse le média {conteneur}")
        time.sleep(5)
    sys.exit("Instagram n'a pas fini de traiter l'image à temps")

def publier(image_url, legende=None, story=False):
    uid = os.environ.get("IG_USER_ID") or "me"
    p = {"image_url": image_url}
    if story: p["media_type"] = "STORIES"
    else: p["caption"] = legende
    c = appel(f"{uid}/media", **p)["id"]
    attendre_pret(c)
    return appel(f"{uid}/media_publish", creation_id=c)["id"]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--date"); ap.add_argument("--essai", action="store_true")
    a = ap.parse_args()
    jour = a.date or datetime.datetime.now(ZoneInfo("Europe/Paris")).date().isoformat()
    cal = json.load(open(os.path.join(os.path.dirname(__file__), "calendrier.json"), encoding="utf-8"))
    entree = next((e for e in cal if e["date"] == jour), None)
    if not entree:
        print(f"Rien de prévu le {jour}."); return
    url = os.environ.get("BASE_URL", "https://exemple/").rstrip("/") + "/" + entree["image"]
    if a.essai:
        print(f"[essai] {jour}\nimage : {url}\nstory : {entree['story']}\n---\n{entree['legende']}"); return
    print("Post publié :", publier(url, entree["legende"]))
    if entree.get("story"):
        print("Story publiée :", publier(url, story=True))

if __name__ == "__main__":
    main()
