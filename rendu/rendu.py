"""Fabrique les visuels des posts (images/jour_XX.jpg) à partir des images du site nordilune.com.
Lancé par GitHub Actions (workflow « Fabriquer les images ») ; modifier D ou M ci-dessous puis relancer."""
import base64, io, pathlib, sys, urllib.request
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent
SITE = "https://nordilune.com"
def b64(p, mime): return f"data:{mime};base64," + base64.b64encode((R/p).read_bytes()).decode()
FD = "node_modules/@fontsource"
fonts = f"""
@font-face{{font-family:Fraunces;font-weight:700;src:url({b64(FD+'/fraunces/files/fraunces-latin-700-normal.woff2','font/woff2')})}}
@font-face{{font-family:Fraunces;font-weight:600;font-style:italic;src:url({b64(FD+'/fraunces/files/fraunces-latin-600-italic.woff2','font/woff2')})}}
@font-face{{font-family:Nunito;font-weight:600;src:url({b64(FD+'/nunito/files/nunito-latin-600-normal.woff2','font/woff2')})}}
@font-face{{font-family:Nunito;font-weight:800;src:url({b64(FD+'/nunito/files/nunito-latin-800-normal.woff2','font/woff2')})}}
"""
SOURCES = {
 "nuit":"/assets/img/v28/vg_nuit-1600.webp","vil":"/assets/img/decors/VIL04.webp","int":"/assets/img/decors/INT04.webp","portail":"/assets/img/decors/MAI02.webp",
 "salut":"/assets/img/pepin-salut.webp","boite":"/assets/img/missions/J01_pepin_boite.webp","hanches":"/assets/img/pepin-hanches.webp","hotte":"/assets/img/pepin-hotte.webp",
 "rire":"/village/img/perso/PEP_pose_03_a1.webp","cloche":"/village/img/perso/PEP_pose_01_a2.webp","malin":"/village/img/perso/PEP_tour_01_a1.webp",
 "d_atelier":"/village/commun/decors/images/atelier-lutins-16x9.webp","d_cantine":"/village/img/decors/cantine.webp","d_fete":"/village/img/decors/cantine_fete.webp",
 "d_enclos":"/village/img/decors/enclos.webp","d_foret":"/village/img/decors/foret_grise.webp","d_poste":"/village/img/decors/poste_rangee.webp",
 "d_sapin":"/village/img/decors/sapin_nu.webp","d_salon":"/village/img/decors/salon_pere_noel.webp","d_chalets":"/assets/img/decors/VIL10.webp",
 "d_grange":"/village/img/decors/grange.webp","d_lac":"/village/img/decors/cabane_lac.webp","d_village":"/assets/img/decors/VIL02.webp"}
I = {}
for k, u in SOURCES.items():
    req = urllib.request.Request(SITE + u, headers={"User-Agent": "Mozilla/5.0 nordilune-social"})
    im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read()))
    buf = io.BytesIO()
    if im.mode in ("RGBA", "LA") or "transparency" in im.info:
        im = im.convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); im.save(buf, "PNG"); mime = "image/png"
    else:
        im.convert("RGB").save(buf, "JPEG", quality=92); mime = "image/jpeg"
    I[k] = f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode()

CSS = fonts + """
*{margin:0;box-sizing:border-box}body{font-family:Nunito;color:#fbf7f0;background:#0a1530;overflow:hidden}
.s{position:relative;overflow:hidden}.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0}
h1{font-family:Fraunces;font-weight:700;line-height:1.03;letter-spacing:-.5px}
em{font-family:Fraunces;font-style:italic;font-weight:600;color:#f2d48a}
.t{position:absolute;left:80px;right:80px}
.brand{position:absolute;left:80px;font-family:Fraunces;font-weight:700;font-size:36px}
.tag{display:inline-block;background:#9e1b2c;color:#fbf7f0;font-weight:800;font-size:30px;padding:12px 26px;border-radius:999px}
.lieu{font-weight:800;font-size:30px;color:#f2d48a;margin-top:22px}
p{font-weight:600;line-height:1.32;color:#f4ebdc}
.char{position:absolute;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45))}
.url{position:absolute;left:80px;font-weight:800;color:#f2d48a}
.card{background:#fbf7f0;color:#2a1a12;border-radius:30px;padding:34px 40px;margin-bottom:26px;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.card b{font-family:Fraunces;font-weight:700;font-size:48px;color:#7a1420;display:block;line-height:1.1}
.card span{display:block;font-weight:600;font-size:34px;color:#5c3e32;margin-top:10px;line-height:1.3}
"""

LIEUX = {"atelier":("L’atelier des lutins","int"),"sapin":("Le grand sapin du village","vil"),"foret":("La forêt","nuit"),
 "poste":("La Poste du Pôle Nord","vil"),"chalets":("Les chalets du village","nuit"),"cantine":("La cantine des lutins","int"),
 "enclos":("L’enclos des rennes","nuit"),"maison":("La maison du Père Noël","portail")}
M = [None,("La boîte magique","atelier"),("Les étoiles en pâte à sel","sapin"),("Le concours des rires","foret"),("La lettre de Pépin","poste"),
 ("Le théâtre d’ombres","foret"),("À qui est cette trace&nbsp;?","foret"),("La boule du grand sapin","sapin"),("La chasse aux trésors de la maison","chalets"),
 ("Le labyrinthe de l’atelier","atelier"),("La commande secrète","cantine"),("Le devine-tête","chalets"),("Le jeu de l’enquête","chalets"),
 ("Le grand tirage des missions","maison"),("Le renne en main","enclos"),("La guirlande de Moufle","atelier"),("La tartine bonhomme de neige","cantine"),
 ("Le sapin plié","sapin"),("Le bowling des rennes","enclos"),("Le traîneau d’essai","enclos"),("La porte des rêves","maison"),
 ("Le paquet mystère","poste"),("Ma lettre au Père Noël","poste"),("Les papillotes de la famille","cantine"),("Le plateau du Père Noël","maison")]
JOURS = ["lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"]
def jour(n): return JOURS[(n) % 7]  # 1er décembre 2026 = mardi

# n: (décor, position du fond, pose, miroir, mise en page, texte)
D = {
 1:("d_atelier","30% 50%","boite",False,"B","Premier matin au Pôle Nord. Votre enfant devient apprenti du Père Noël, et Pépin lui confie sa toute première mission. Le village compte sur lui jusqu’au&nbsp;24."),
 2:("d_sapin","50% 50%","salut",False,"A","Le grand sapin du village a perdu ses décorations. Avec de la farine, du sel et de l’eau, votre apprenti façonne des étoiles pour le regarnir. Tout est déjà dans la cuisine."),
 3:("d_lac","40% 50%","rire",False,"C","Mission&nbsp;: faire rire toute la famille avant de partir à l’école. Grimaces, devinettes, imitations… Pépin compte les éclats de rire."),
 4:("d_poste","40% 50%","malin",True,"B","Pépin a écrit une lettre. Votre enfant la cache quelque part dans la maison… et quelqu’un devra la retrouver."),
 5:("nuit","25% 50%","cloche",False,"A","Samedi, la mission est plus longue. Une lampe de poche, un mur, deux mains&nbsp;: votre enfant invente une histoire en ombres."),
 6:("d_foret","70% 50%","hanches",True,"C","Des traces dans la neige de la forêt… À qui sont-elles&nbsp;? Votre apprenti mène l’enquête&nbsp;: il observe, il compare, il devine."),
 7:("d_village","50% 50%","hotte",False,"B","Une seule boule, mais LA boule du grand sapin. Votre enfant la fabrique avec ce qu’il trouve à la maison, et le sapin du village reprend des couleurs."),
 8:("d_chalets","50% 50%","boite",False,"A","Et si le trésor était chez vous&nbsp;? Une chasse aux trésors dans sa propre maison, sans rien acheter. Votre enfant suit les indices."),
 9:("d_atelier","50% 50%","malin",False,"C","Mercredi, mission longue&nbsp;: le labyrinthe de l’atelier des lutins attend votre apprenti. De la patience, de la réflexion… et Pépin pour l’encourager."),
 10:("d_cantine","35% 50%","rire",True,"B","Chut… La cantine des lutins a reçu une commande secrète. Votre apprenti la prépare avec ce qu’il y a dans la cuisine."),
 11:("nuit","75% 50%","salut",True,"A","Qui suis-je&nbsp;? Le devine-tête des chalets, avec des personnages que tous les enfants connaissent. Parfait à table, en famille, ce soir."),
 12:("d_chalets","30% 50%","cloche",True,"C","Samedi d’enquête aux chalets du village. Une loupe imaginaire, des questions, des indices&nbsp;: votre apprenti a du travail."),
 13:("d_salon","20% 50%","hotte",False,"A","Dans la maison du Père Noël, c’est le grand tirage des missions. Un tirage au sort pour pimenter le dimanche."),
 14:("d_enclos","30% 50%","hanches",False,"B","Un renne… fait main. Direction l’enclos des rennes pour fabriquer un petit renne avec ce qu’il y a à la maison."),
 15:("int","50% 50%","boite",True,"C","Moufle a besoin d’une guirlande pour l’atelier des lutins. Une feuille, des ciseaux, quelques plis&nbsp;: votre apprenti découpe, la guirlande s’allonge."),
 16:("d_cantine","70% 50%","salut",False,"A","Le petit-déjeuner le plus mignon de l’Avent. Aujourd’hui, à la cantine des lutins, on fait un bonhomme de neige… dans sa tartine."),
 17:("d_sapin","65% 50%","malin",False,"B","Une feuille, quelques plis, et un sapin apparaît. Le grand sapin du village est presque réparé&nbsp;: encore une semaine&nbsp;!"),
 18:("d_enclos","75% 50%","rire",False,"C","Strike&nbsp;! Les rennes ont ouvert leur bowling. Des quilles improvisées avec ce qu’il y a à la maison, une balle, et la famille s’affronte."),
 19:("d_grange","70% 50%","cloche",False,"A","J-6&nbsp;! Le traîneau du Père Noël attend dans la grange. Avant le grand soir, il faut un essai… et ce sont vos apprentis qui s’en chargent."),
 20:("portail","50% 50%","hanches",True,"B","Dans la maison du Père Noël, une porte s’ouvre sur les rêves. Une mission douce pour un dimanche, à faire au calme."),
 21:("d_poste","75% 50%","hotte",False,"C","Un paquet est arrivé à la Poste du Pôle Nord. Que contient-il&nbsp;? Début des vacances&nbsp;: la mission est plus longue aujourd’hui."),
 22:("d_poste","20% 50%","salut",True,"A","Le grand jour du courrier. Chaque apprenti écrit sa lettre au Père Noël, à déposer à la Poste du Pôle Nord."),
 23:("d_fete","60% 50%","rire",True,"B","Veille de réveillon. Toute la famille prépare ses papillotes pour la grande table de fête de la cantine des lutins."),
 24:("d_salon","80% 50%","cloche",True,"C","Ce soir, il passe. Dernière mission&nbsp;: préparer le plateau du Père Noël. Grâce à vos apprentis, le village est réparé. Joyeux Noël&nbsp;!"),
}
PIED = "Avec ce qu’il y a à la maison · rien à imprimer"

def day_slide(n):
    titre, lieu = M[n]; ln, _ = LIEUX[lieu]; bg, pos, pose, mir, lay, txt = D[n]
    tag = f"Jour {n} · {jour(n)} {n} décembre"
    fl = "transform:scaleX(-1);" if mir else ""
    hs = 92 if len(titre) < 24 else 78
    if lay in "AB":
        side = "right:30px" if lay == "A" else "left:30px"
        ch = 560 if pose != "hotte" else 470
        return f"""<div class=s style="width:1080px;height:1350px"><div class=bg style="background-image:url({I[bg]});background-position:{pos}"></div>
<div class=sh style="background:linear-gradient(180deg,rgba(10,21,48,.95) 0%,rgba(10,21,48,.86) 40%,rgba(10,21,48,.15) 68%,rgba(10,21,48,.6) 100%)"></div>
<div class=brand style="top:56px">Nordilune</div>
<div class=t style="top:140px"><span class=tag>{tag}</span>
<h1 style="font-size:{hs}px;margin-top:28px">{titre}</h1>
<div class=lieu>📍 {ln}</div>
<p style="font-size:37px;margin-top:26px">{txt}</p></div>
<img class=char src="{I[pose]}" style="height:{ch}px;{side};bottom:24px;{fl}">
<div class=url style="bottom:64px;font-size:36px;{'left:auto;right:80px;text-align:right' if lay=='B' else ''}">nordilune.com<br><span style="font-size:24px;font-weight:600;color:#e9dfcf">{PIED}</span></div></div>"""
    # C : fond bien visible en haut, carte de mission crème en bas
    return f"""<div class=s style="width:1080px;height:1350px"><div class=bg style="background-image:url({I[bg]});background-position:{pos}"></div>
<div class=sh style="background:linear-gradient(180deg,rgba(10,21,48,.75) 0%,rgba(10,21,48,0) 22%)"></div>
<div class=brand style="top:56px">Nordilune</div>
<div style="position:absolute;top:56px;right:70px"><span class=tag>{tag}</span></div>
<div style="position:absolute;left:50px;right:50px;bottom:50px">
<img src="{I[pose]}" style="display:block;height:{420 if pose!='hotte' else 360}px;margin:0 30px -40px auto;position:relative;z-index:0;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45));{fl}">
<div style="position:relative;z-index:1;background:#fbf7f0;color:#2a1a12;border-radius:36px;padding:48px 56px 44px;box-shadow:0 20px 50px rgba(0,0,0,.45)">
<div style="font-weight:800;font-size:28px;color:#9e1b2c">📍 {ln}</div>
<h1 style="font-size:{hs-6}px;margin-top:14px;color:#123d29">{titre}</h1>
<p style="font-size:35px;margin-top:20px;color:#4a3328">{txt}</p>
<div style="margin-top:26px;display:flex;justify-content:space-between;align-items:baseline"><span style="font-weight:800;font-size:34px;color:#9e1b2c">nordilune.com</span><span style="font-weight:600;font-size:23px;color:#7a6455">{PIED}</span></div></div></div></div>"""


out = R.parent/"images"; out.mkdir(exist_ok=True)
jours = [int(a) for a in sys.argv[1:]] or range(1, 25)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
    for n in jours:
        pg.set_content(f"<html><head><style>{CSS}</style></head><body>{day_slide(n)}</body></html>"); pg.wait_for_timeout(300)
        Image.open(io.BytesIO(pg.screenshot())).convert("RGB").save(out/f"jour_{n:02d}.jpg", quality=85, optimize=True)
        print("jour", n, "ok")
    b.close()
