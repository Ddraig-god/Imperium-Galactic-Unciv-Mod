#!/usr/bin/env python3
"""Gera icones originais (branco sobre transparente, 100x100) para mods do Unciv
e empacota o atlas libGDX (game.png + game.atlas) na raiz do mod.
Uso: python3 tools/generate_icons.py [pasta-do-mod]
"""
import json, math, os, sys
from PIL import Image, ImageDraw

S = 400  # supersample, reduz para 100
W = (255, 255, 255, 255)
CLEAR = (0, 0, 0, 0)

def canvas():
    im = Image.new("RGBA", (S, S), CLEAR)
    return im, ImageDraw.Draw(im)

def poly(d, pts, fill=W):
    d.polygon([(x*S/100, y*S/100) for x, y in pts], fill=fill)

def ell(d, box, fill=W, outline=None, width=0):
    d.ellipse([box[0]*S/100, box[1]*S/100, box[2]*S/100, box[3]*S/100],
              fill=fill, outline=outline, width=int(width*S/100) if width else 1)

def rect(d, box, fill=W):
    d.rectangle([box[0]*S/100, box[1]*S/100, box[2]*S/100, box[3]*S/100], fill=fill)

def line(d, pts, width=7, fill=W):
    d.line([(x*S/100, y*S/100) for x, y in pts], fill=fill, width=int(width*S/100), joint="curve")

def ring(d, cx, cy, r, width=9):
    ell(d, (cx-r, cy-r, cx+r, cy+r), fill=None, outline=W, width=width)

def star(d, cx=50, cy=50, r=38, points=5, inner=0.45, rot=-90):
    pts = []
    for i in range(points*2):
        ang = math.radians(rot + i*180/points)
        rad = r if i % 2 == 0 else r*inner
        pts.append((cx+rad*math.cos(ang), cy+rad*math.sin(ang)))
    poly(d, pts)

def gear(d, cx=50, cy=50, r=34, teeth=8):
    for i in range(teeth):
        a = math.radians(i*360/teeth)
        x, y = cx+(r)*math.cos(a), cy+(r)*math.sin(a)
        ell(d, (x-9, y-9, x+9, y+9))
    ell(d, (cx-r, cy-r, cx+r, cy+r))
    ell(d, (cx-14, cy-14, cx+14, cy+14), fill=CLEAR)

def ship(d, big=False, hover=False):
    # casco apontando para a direita, ponte, motores
    poly(d, [(8,58),(30,40),(62,34),(92,50),(62,66),(30,72)])
    poly(d, [(38,40),(52,24),(64,24),(70,36),(52,38)])          # ponte
    poly(d, [(30,72),(18,88),(38,80),(52,72)])                   # asa inferior
    poly(d, [(30,40),(16,24),(40,32),(52,38)])                   # asa superior
    ell(d, (78,45,88,55), fill=CLEAR)                             # janela
    for y in (46,58):
        poly(d, [(8,y),(0,y+5),(8,y+10)])                         # chama
    if hover:
        for x in (30,50,70):
            line(d, [(x,78),(x,90)], 5)
    if big:
        rect(d, (44,14,58,26)); ell(d, (47,8,55,16))

def fighter(d):
    poly(d, [(50,6),(62,44),(94,78),(70,78),(58,62),(58,88),(42,88),(42,62),(30,78),(6,78),(38,44)])
    ell(d, (44,30,56,52), fill=CLEAR)

def mech(d, titan=False):
    rect(d, (34,18,66,48))                                        # torso
    ell(d, (42,6,58,22))                                          # cabeca
    ell(d, (46,11,54,17), fill=CLEAR)
    poly(d, [(34,22),(14,34),(20,62),(32,52)])                    # braco E
    poly(d, [(66,22),(86,34),(80,62),(68,52)])                    # braco D
    rect(d, (12,58,24,76)); rect(d, (76,58,88,76))                # armas
    poly(d, [(38,48),(48,48),(46,84),(34,84)])                    # perna E
    poly(d, [(52,48),(62,48),(66,84),(54,84)])                    # perna D
    rect(d, (30,84,50,92)); rect(d, (50,84,70,92))                # pes
    if titan:
        poly(d, [(50,0),(58,14),(42,14)])
        rect(d, (26,26,74,34))

def infantry(d, elite=False):
    ell(d, (40,8,60,28))                                          # capacete
    rect(d, (36,28,64,62))                                        # armadura
    poly(d, [(36,34),(18,52),(26,60),(38,48)])
    poly(d, [(64,34),(82,48),(90,42),(68,26)])                    # braco c/ arma
    line(d, [(70,44),(96,30)], 8)                                 # rifle
    poly(d, [(38,62),(48,62),(46,92),(34,92)])
    poly(d, [(52,62),(62,62),(66,92),(54,92)])
    ell(d, (44,16,56,22), fill=CLEAR)                             # visor
    if elite:
        poly(d, [(36,28),(20,14),(30,36)]); poly(d, [(64,28),(80,14),(70,36)])

def tank(d):
    poly(d, [(10,66),(90,66),(84,84),(16,84)])                    # casco
    for x in (22,38,54,70):
        ell(d, (x-7,72,x+7,90), fill=CLEAR)
        ell(d, (x-4,75,x+4,87))
    poly(d, [(32,66),(40,44),(64,44),(72,66)])                    # torre
    line(d, [(62,50),(98,42)], 9)                                 # canhao

def artillery(d):
    poly(d, [(14,78),(86,78),(78,92),(22,92)])
    for x in (28,50,72):
        ell(d, (x-8,78,x+8,94), fill=CLEAR); ell(d, (x-4,82,x+4,90))
    line(d, [(38,76),(84,26)], 13)                                # cano longo
    rect(d, (28,60,50,80))

def drone(d, swarm=False):
    if swarm:
        for cx, cy, r in [(30,34,16),(66,28,13),(50,62,18),(78,66,11),(24,72,10)]:
            ell(d, (cx-r,cy-r,cx+r,cy+r)); ell(d, (cx-4,cy-4,cx+4,cy+4), fill=CLEAR)
    else:
        ell(d, (26,26,74,74)); ell(d, (42,42,58,58), fill=CLEAR)
        for a in (45,135,225,315):
            x, y = 50+38*math.cos(math.radians(a)), 50+38*math.sin(math.radians(a))
            line(d, [(50,50),(x,y)], 6); ell(d, (x-8,y-8,x+8,y+8))

def missile(d, bomb=False):
    if bomb:
        ell(d, (34,14,66,72)); poly(d, [(38,68),(24,92),(44,80)]); poly(d, [(62,68),(76,92),(56,80)])
        ell(d, (44,34,56,50), fill=CLEAR)
    else:
        poly(d, [(50,4),(64,34),(64,72),(36,72),(36,34)])
        poly(d, [(36,58),(18,88),(36,80)]); poly(d, [(64,58),(82,88),(64,80)])
        poly(d, [(42,72),(58,72),(50,96)])
        ell(d, (44,30,56,44), fill=CLEAR)

def building(d, kind="generic"):
    if kind == "bank":
        ell(d, (18,18,82,82)); ell(d, (28,28,72,72), fill=CLEAR)
        rect(d, (45,34,55,66)); rect(d, (36,42,64,50)); rect(d, (36,56,64,64))
    elif kind == "market":
        poly(d, [(14,40),(86,40),(78,22),(22,22)])
        for x in (22,38,54,70):
            rect(d, (x,44,x+7,84))
        rect(d, (14,84,86,92))
    elif kind == "portal":
        ring(d, 50, 50, 38, 10); ring(d, 50, 50, 22, 7); star(d, 50, 50, 12, 4, 0.35)
    elif kind == "shield":
        poly(d, [(50,6),(84,18),(84,48),(50,94),(16,48),(16,18)])
        poly(d, [(50,20),(70,28),(70,46),(50,76),(30,46),(30,28)], fill=CLEAR)
        star(d, 50, 46, 14, 5)
    elif kind == "lab":
        poly(d, [(42,8),(58,8),(58,34),(78,80),(70,92),(30,92),(22,80),(42,34)])
        ell(d, (38,66,50,78), fill=CLEAR); ell(d, (52,52,62,62), fill=CLEAR)
    elif kind == "factory":
        rect(d, (12,52,88,90)); rect(d, (18,22,30,52)); rect(d, (38,14,50,52))
        for x in (24,44,64):
            rect(d, (x,64,x+12,80), fill=CLEAR)
    elif kind == "temple":
        poly(d, [(50,8),(90,34),(10,34)]); rect(d, (16,40,84,48))
        for x in (24,42,60):
            rect(d, (x,52,x+9,84))
        rect(d, (12,84,88,92)); star(d, 50, 24, 8, 4, 0.35)
    elif kind == "lighthouse":
        poly(d, [(40,92),(46,34),(54,34),(60,92)])
        rect(d, (42,24,58,36)); star(d, 50, 16, 14, 4, 0.3)
        line(d, [(36,18),(12,8)], 5); line(d, [(64,18),(88,8)], 5)
        rect(d, (43,54,57,62), fill=CLEAR)
    elif kind == "throne":
        poly(d, [(28,88),(28,30),(40,48),(50,18),(60,48),(72,30),(72,88)])
        rect(d, (22,88,78,95)); ell(d, (43,58,57,72), fill=CLEAR)
    elif kind == "dome":
        d.pieslice([12*S/100,18*S/100,88*S/100,94*S/100], 180, 360, fill=W)
        rect(d, (12,56,88,64)); rect(d, (44,64,56,92))
        ell(d, (30,34,42,46), fill=CLEAR); ell(d, (60,30,70,40), fill=CLEAR)
    elif kind == "tower":
        poly(d, [(36,92),(42,26),(58,26),(64,92)])
        ell(d, (38,8,62,28)); ell(d, (45,14,55,24), fill=CLEAR)
        rect(d, (44,48,56,60), fill=CLEAR)
    elif kind == "ring":
        ring(d, 50, 50, 36, 12); ell(d, (42,42,58,58))
    elif kind == "garden":
        line(d, [(50,92),(50,48)], 8)
        ell(d, (18,22,52,52)); ell(d, (48,14,82,48)); ell(d, (34,38,68,66))
    elif kind == "pyramid":
        poly(d, [(50,10),(92,90),(8,90)])
        poly(d, [(50,10),(66,90),(50,90)], fill=CLEAR)
        ell(d, (44,58,56,70))
    elif kind == "nest":
        ell(d, (14,44,86,92)); ell(d, (28,24,52,58)); ell(d, (50,18,76,54))
        ell(d, (38,58,50,72), fill=CLEAR); ell(d, (56,64,66,76), fill=CLEAR)
    else:
        rect(d, (24,34,76,92)); poly(d, [(50,8),(84,36),(16,36)])
        for x in (34,52):
            for y in (48,66):
                rect(d, (x,y,x+12,y+12), fill=CLEAR)

def emblem(d, kind):
    if kind == "eagle":  # aguia estilizada propria
        poly(d, [(50,30),(60,48),(94,26),(82,58),(62,56),(64,84),(50,70),(36,84),(38,56),(18,58),(6,26),(40,48)])
        ell(d, (43,12,57,28)); poly(d, [(57,18),(70,22),(56,28)])
    elif kind == "skull":
        ell(d, (24,12,76,66)); rect(d, (36,58,64,84))
        ell(d, (32,34,46,50), fill=CLEAR); ell(d, (54,34,68,50), fill=CLEAR)
        poly(d, [(50,48),(44,62),(56,62)], fill=CLEAR)
        for x in (40,48,56):
            rect(d, (x,70,x+4,84), fill=CLEAR)
    elif kind == "gear":
        gear(d)
    elif kind == "star":
        star(d, 50, 50, 42, 5)
    elif kind == "sun":
        ell(d, (30,30,70,70))
        for i in range(8):
            a = math.radians(i*45)
            line(d, [(50+28*math.cos(a),50+28*math.sin(a)),(50+44*math.cos(a),50+44*math.sin(a))], 8)
    elif kind == "wave":
        for j, y in enumerate((34,52,70)):
            pts = [(8+i*6, y+10*math.sin(math.radians(i*60+j*40))) for i in range(15)]
            line(d, pts, 8)
    elif kind == "leaf":
        poly(d, [(50,6),(86,42),(64,88),(36,88),(14,42)])
        line(d, [(50,14),(50,86)], 6, fill=CLEAR)
    elif kind == "moon":
        ell(d, (18,10,82,90)); ell(d, (42,4,94,82), fill=CLEAR)
        star(d, 74, 24, 12, 4, 0.35)
    elif kind == "eye":
        poly(d, [(6,50),(50,18),(94,50),(50,82)])
        ell(d, (36,34,64,66), fill=CLEAR); ell(d, (44,42,56,58))
    elif kind == "claw":
        for i, x in enumerate((26,50,74)):
            poly(d, [(x-11,10),(x+11,10),(x+3,78),(x-6,90)])
    elif kind == "spiral":
        pts = []
        for i in range(80):
            a = i/80*math.pi*5; r = 4+i/80*38
            pts.append((50+r*math.cos(a), 50+r*math.sin(a)))
        line(d, pts, 8)
    elif kind == "diamond":
        poly(d, [(50,6),(86,38),(50,94),(14,38)])
        poly(d, [(14,38),(86,38),(50,58)], fill=CLEAR)
    elif kind == "anchor":
        ring(d, 50, 18, 10, 7); line(d, [(50,28),(50,86)], 9)
        line(d, [(28,44),(72,44)], 8)
        d.arc([16*S/100,44*S/100,84*S/100,96*S/100], 20, 160, fill=W, width=int(9*S/100))
    elif kind == "sword":
        poly(d, [(50,4),(60,20),(56,64),(44,64),(40,20)])
        rect(d, (28,64,72,72)); rect(d, (45,72,55,88)); ell(d, (42,86,58,98))
    elif kind == "atom":
        ell(d, (42,42,58,58))
        for ang in (0,60,120):
            pts = []
            for i in range(41):
                t = i/40*2*math.pi
                x, y = 42*math.cos(t), 16*math.sin(t)
                ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                pts.append((50+x*ca-y*sa, 50+x*sa+y*ca))
            line(d, pts, 5)
    elif kind == "coin":
        building(d, "bank")
    elif kind == "flask":
        building(d, "lab")
    elif kind == "dna":
        for sgn in (1,-1):
            pts = [(50+sgn*24*math.sin(math.radians(i*9)), 8+i*2.1) for i in range(41)]
            line(d, pts, 6)
        for i in range(6):
            y = 16+i*14; wdt = 24*abs(math.sin(math.radians((y-8)/2.1*9)))
            line(d, [(50-wdt,y),(50+wdt,y)], 5)
    elif kind == "rocket":
        missile(d)
    elif kind == "gem":
        emblem(d, "diamond")
    elif kind == "shield":
        building(d, "shield")
    elif kind == "portal":
        building(d, "portal")
    elif kind == "book":
        poly(d, [(50,22),(24,12),(24,84),(50,92),(76,84),(76,12)])
        line(d, [(50,22),(50,92)], 6, fill=CLEAR)
    elif kind == "scales":
        line(d, [(50,12),(50,82)], 8); line(d, [(16,26),(84,26)], 7)
        poly(d, [(16,26),(4,54),(28,54)]); poly(d, [(84,26),(72,54),(96,54)])
        rect(d, (34,82,66,90)); ell(d, (42,4,58,20))
    elif kind == "heart":
        poly(d, [(50,90),(14,52),(20,22),(42,18),(50,34),(58,18),(80,22),(86,52)])
    elif kind == "bio":
        ell(d, (34,34,66,66))
        for i in range(3):
            a = math.radians(90+i*120)
            x, y = 50+30*math.cos(a), 50+30*math.sin(a)
            ell(d, (x-16,y-16,x+16,y+16))
        ell(d, (42,42,58,58), fill=CLEAR)
    else:
        star(d, 50, 50, 40, 6, 0.55)

NATION_EMBLEMS = [
    ("humanidade", "eagle"), ("anjos de aco", "sword"), ("ork", "skull"),
    ("aeldari", "eye"), ("necron", "spiral"), ("tyranid", "claw"),
    ("caos", "star"), ("tau", "sun"), ("mechanicus", "gear"),
    ("aurelia", "sun"), ("kestravia", "sword"), ("sylvaris", "leaf"),
    ("qamar", "moon"), ("nortania", "gear"), ("vexal", "eye"),
    ("portos livres", "anchor"),
]

def pick(name, category):
    n = name.lower()
    if category == "NationIcons":
        for key, kind in NATION_EMBLEMS:
            if key in n: return ("emblem", kind)
        return ("emblem", "star")
    if category in ("BuildingIcons","ResourceIcons","TechIcons","PolicyIcons","UnitPromotionIcons"):
        pass
    if category == "UnitIcons":
        # unidades
        if any(k in n for k in ("torpedo","missil","exterminatus")): return ("missile", False)
        if "bomba" in n or "arma de materia" in n: return ("missile", True)
        if "drone" in n: return ("drone", "enxame" in n)
        if "mech" in n or "andador" in n or "cavaleiro" in n or "tita de" in n or "onagro" in n:
            return ("mech", "tita de" in n or "mech tita" in n or "cavaleiro" in n)
        if "tanque" in n: return ("tank",)
        if "artilharia" in n: return ("artillery",)
        if "caca" in n and "hangar" not in n: return ("fighter",)
        if any(k in n for k in ("hover","antigravidade","atmosferico")): return ("ship", False, True)
        if any(k in n for k in ("nave","corveta","fragata","cruzador","encouracado","destroier",
                                "supercruzador","porta-","sonda","transporte","cargueiro","lanca",
                                "vela","guardiao","mente")):
            return ("ship", any(k in n for k in ("encouracado","supercruzador","mae","batalha")), False)
        if any(k in n for k in ("infantaria","fuzileiro","guarda","marine","boyz","nob","guerreiro",
                                "hormagaunte","genestealer","carnifex","possuido","skitarii","psiquico",
                                "vidente","imortal","exterminador","batedor","medico","engenheiro",
                                "antiaerea","veiculo","armadura de batalha","maquina demonio")):
            return ("infantry", any(k in n for k in ("exterminador","elite","supremo","carnifex","demonio")))
    if category == "BuildingIcons":
        for keys, kind in [
            (("banco","bolsa","credito","casa de"), "bank"),
            (("mercado","camara de comercio","porto comercial","porto franco"), "market"),
            (("portal","teleporte"), "portal"),
            (("escudo","abrigo","muralha","bateria"), "shield"),
            (("laboratorio","observatorio","centro de dados","nucleo"), "lab"),
            (("fabrica","forja","refinaria","complexo","usina","arsenal","estaleiro","docas","oficina","hangar","plataforma"), "factory"),
            (("templo","catedral","academia","ministerio","administracao","centro do bem"), "temple"),
            (("farol",), "lighthouse"),
            (("trono","capital economica","sede corporativa"), "throne"),
            (("cupula","arcologia","resort","camara de mutacao"), "dome"),
            (("torre","quartel","bastiao","fortaleza","embaixada"), "tower"),
            (("anel","rede neural"), "ring"),
            (("jardim","poco de biomassa"), "garden"),
            (("piramide",), "pyramid"),
            (("ninho","cripta"), "nest"),
            (("porto espacial","centro de logistica","hub"), "tower"),
            (("gerador","reator"), "atom"),
        ]:
            if any(k in n for k in keys):
                return ("emblem", "atom") if kind == "atom" else ("building", kind)
        return ("building", "generic")
    if category == "ResourceIcons":
        if "cristai" in n or "adamantium" in n or "titanio" in n: return ("emblem", "gem")
        if "antimateria" in n or "psiquico" in n: return ("emblem", "atom")
        if "biomassa" in n or "especiaria" in n: return ("emblem", "leaf")
        if "helio" in n or "prometio" in n: return ("emblem", "sun")
        return ("emblem", "book")
    if category == "UnitPromotionIcons":
        if "motor" in n or "avanco" in n: return ("emblem", "rocket")
        if "escudo" in n or "blindagem" in n: return ("emblem", "shield")
        if "salto" in n: return ("emblem", "portal")
        if "regeneracao" in n: return ("emblem", "heart")
        if "furia" in n: return ("emblem", "claw")
        return ("emblem", "star")
    if category == "PolicyIcons":
        if "comercio" in n or "economia" in n: return ("emblem", "coin")
        if "fe" in n: return ("emblem", "sun")
        if "guerra" in n or "frota" in n or "mobilizacao" in n: return ("emblem", "sword")
        if "colonizacao" in n: return ("emblem", "anchor")
        return ("emblem", "star")
    # tecnologias e resto
    for keys, kind in [
        (("banco","credito","mercado","comercio","turismo","corporac","economia","prosperidade","padrao"), "coin"),
        (("psiquic","warp","consciencia","apoteose","mutacao","biomassa","bioarma","enxame","terraformacao","jardim"), "dna"),
        (("inteligencia artificial","redes neurais","dados","sensores","cartografia","navegacao"), "eye"),
        (("dobra","teleporte","portal","singularidade","antimateria","fusao","energia","materia"), "atom"),
        (("escudo","blindagem","defesa","ceramita","necrodermis"), "shield"),
        (("arma","guerra","exterminio","exterminatus","cerco","tanque","tita","andador","mech","exoarmadura"), "sword"),
        (("propulsao","caca","frota","hover","atmosferica","colonizacao","logistica","rotas","suprimento","administracao"), "rocket"),
        (("mineracao","industria","engenharia","forja","megaestrutura","estaleiro"), "gear"),
        (("diplomacia","doutrina","fe"), "scales"),
    ]:
        if any(k in n for k in keys): return ("emblem", kind)
    return ("emblem", "gear")

def draw_icon(name, category):
    im, d = canvas()
    spec = pick(name, category)
    fn = {"ship": ship, "fighter": fighter, "mech": mech, "infantry": infantry,
          "tank": tank, "artillery": artillery, "drone": drone, "missile": missile,
          "building": building, "emblem": emblem}[spec[0]]
    fn(d, *spec[1:])
    return im.resize((100, 100), Image.LANCZOS)

CATEGORIES = [
    ("Nations.json", "NationIcons"), ("Units.json", "UnitIcons"),
    ("Buildings.json", "BuildingIcons"), ("Techs.json", "TechIcons"),
    ("TileResources.json", "ResourceIcons"), ("UnitPromotions.json", "UnitPromotionIcons"),
    ("Policies.json", "PolicyIcons"),
]

def names_in(path):
    data = json.load(open(path, encoding="utf-8"))
    out = []
    for x in data:
        if not isinstance(x, dict): continue
        if "name" in x: out.append(x["name"])
        for t in x.get("techs", []): out.append(t["name"])
        for p in x.get("policies", []):
            if "name" in p: out.append(p["name"])
    return out

def main(mod_dir):
    icons = []  # (categoria, nome, imagem)
    for fname, cat in CATEGORIES:
        path = os.path.join(mod_dir, "jsons", fname)
        if not os.path.exists(path): continue
        for name in names_in(path):
            im = draw_icon(name, cat)
            dest = os.path.join(mod_dir, "Images", cat, name + ".png")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            im.save(dest)
            icons.append((cat, name, im))
    # atlas libGDX: grade com padding 8, largura max 2048
    pad, cell = 8, 100
    cols = min(len(icons), (2048 - pad) // (cell + pad))
    rows = math.ceil(len(icons) / cols)
    Wpx, Hpx = pad + cols*(cell+pad), pad + rows*(cell+pad)
    atlas = Image.new("RGBA", (Wpx, Hpx), CLEAR)
    lines = ["", "game.png", f"size: {Wpx}, {Hpx}", "format: RGBA8888",
             "filter: Linear, Linear", "repeat: none"]
    for i, (cat, name, im) in enumerate(icons):
        x = pad + (i % cols)*(cell+pad); y = pad + (i // cols)*(cell+pad)
        atlas.paste(im, (x, y))
        lines += [f"{cat}/{name}", "  rotate: false", f"  xy: {x}, {y}",
                  f"  size: {cell}, {cell}", f"  orig: {cell}, {cell}",
                  "  offset: 0, 0", "  index: -1"]
    atlas.save(os.path.join(mod_dir, "game.png"))
    with open(os.path.join(mod_dir, "game.atlas"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(mod_dir, "Atlases.json"), "w", encoding="utf-8") as f:
        f.write("[game]\n")
    print(f"{mod_dir}: {len(icons)} icones, atlas {Wpx}x{Hpx}")
    return icons

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
