#!/usr/bin/env python3
"""Compose des slides de carrousel Instagram (1080x1350, 4:5) selon une CHARTE
configurable : n'importe quelle marque, theme, couleurs, polices et logo.

- Titre : police de titre de la charte, CAPITALES, couleur configurable.
          Position (haut/bas) determinee par photo (voir analyze_creux.py),
          jamais fixe ou devinee a l'oeil. Scrim sombre pour la lisibilite.
- Corps : police de corps de la charte, dans un bloc arrondi de couleur
          configurable (bloc opaque = lisible sur toute photo) par defaut ;
          peut aussi flotter sans bloc (--body-bubble false par slide) si la
          photo est assez calme a cet endroit. Un corps vide ("") n'affiche
          rien du tout : utile sur la slide de cloture pour ne garder que
          titre + logo.
- Logo  : optionnel. Si fourni, pose avec une ombre portee douce (glow flou),
          jamais un chip/pastille blanc plein par defaut. Un chip sombre
          semi-opaque peut etre active au cas par cas si la zone est chargee
          (logo_chip=true dans le plan, voir analyze_creux.py). Si le PNG
          fourni a un fond oppose (couleur unie non transparente), il est
          automatiquement "dekeye" (fond rendu transparent) avant usage -
          jamais garde tel quel avec son carre de fond visible.

La charte (couleurs, polices) vient d'un fichier charte.json via --charte, ou
de valeurs par defaut sobres si absent.

Usage :
  python3 compose.py --plan plan.json --photos photos/ --out slides/ \
      --charte charte.json --logo logo.png --naming num
  python3 compose.py --single --image p.jpg --title "T" --body "..." \
      --variant cover --charte charte.json --logo logo.png --out slide.jpg

plan.json, un objet par slide dans "slides" :
{
  "n": 1, "image": "01.jpg", "variant": "cover", "logo": true,
  "title": "...", "body": "", 
  "title_pos": "bottom", "body_pos": "top", "logo_chip": false,
  "body_bubble": true
}
title_pos / body_pos / logo_chip doivent venir de analyze_creux.py, jamais
d'une estimation visuelle manuelle (source de superpositions texte/sujet).
"""
import argparse, json, os, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
MARGIN = 70
LOGO_W = 300
LOGO_TOP = 50

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.abspath(os.environ.get("CARROUSEL_FONT_DIR", os.path.join(HERE, "..", "assets", "fonts")))

DEFAUT = {
    "couleur_bloc": "#1D3F57",
    "couleur_texte_bloc": "#FFFFFF",
    "couleur_titre": "#FFFFFF",
    "police_titre": "Anton",
    "police_corps": "Poppins",
    "filtre_hexs": [],
    "filtre_force": 0.22,
}

def hex_to_rgba(h, alpha=255):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return (r, g, b, alpha)

def charger_charte(chemin):
    charte = dict(DEFAUT)
    if chemin and os.path.exists(chemin):
        try:
            with open(chemin, encoding="utf-8") as f:
                data = json.load(f)
            for k in DEFAUT:
                if data.get(k):
                    charte[k] = data[k]
        except Exception as e:
            print("charte illisible, valeurs par defaut utilisees:", e)
    return charte

def _slug(nom):
    return "".join(c for c in nom.lower() if c.isalnum())

def ensure_google_font(nom, gras=True):
    os.makedirs(FONT_DIR, exist_ok=True)
    slug = _slug(nom)
    for f in os.listdir(FONT_DIR):
        if f.lower().endswith(".ttf") and _slug(f.rsplit(".", 1)[0].split("-")[0]) == slug:
            return os.path.join(FONT_DIR, f)
    nospace = nom.replace(' ', '')
    # Noms de fichiers possibles : statiques (Nom-Bold.ttf) ET variables (Nom[wght].ttf).
    if gras:
        noms_fichier = [f"{nospace}-Bold.ttf", f"{nospace}-SemiBold.ttf", f"{nospace}-Medium.ttf", f"{nospace}-Regular.ttf"]
    else:
        noms_fichier = [f"{nospace}-Regular.ttf", f"{nospace}-Medium.ttf"]
    noms_fichier += [f"{nospace}[wght].ttf", f"{nospace}[opsz,wght].ttf", f"{nospace}-VariableFont_wght.ttf"]
    base = "https://github.com/google/fonts/raw/main"
    for lic in ["ofl", "apache"]:
        for nf in noms_fichier:
            from urllib.parse import quote
            url = f"{base}/{lic}/{slug}/{quote(nf)}"
            dest = os.path.join(FONT_DIR, nf.replace("[", "_").replace("]", "_").replace(",", "_"))
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                data = urllib.request.urlopen(req, timeout=20).read()
                if data[:4] in (b"\x00\x01\x00\x00", b"OTTO", b"true", b"ttcf") and len(data) > 5000:
                    with open(dest, "wb") as fp:
                        fp.write(data)
                    return dest
            except Exception:
                continue
    repli = os.path.join(FONT_DIR, "Anton-Regular.ttf" if gras else "GowunDodum-Regular.ttf")
    return repli if os.path.exists(repli) else None

def cover_crop(im, w, h):
    im = im.convert("RGB")
    sr = im.width / im.height; dr = w / h
    if sr > dr: nh = h; nw = int(h * sr)
    else: nw = w; nh = int(w / sr)
    im = im.resize((nw, nh), Image.LANCZOS)
    l = (nw - w) // 2; t = (nh - h) // 2
    return im.crop((l, t, l + w, t + h))

def fit_font(path, text, max_w, start, min_size):
    s = start
    while s > min_size:
        f = ImageFont.truetype(path, s)
        if f.getbbox(text)[2] <= max_w: return f
        s -= 2
    return ImageFont.truetype(path, min_size)

def wrap(text, font, max_w, draw):
    out = []; cur = ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out

def teinte_charte(im, hexs, force=0.22):
    """Voile leger optionnel aux couleurs de la charte : un degrade diagonal
    (rose->violet->bleu, ou toute liste de couleurs 'filtre_hexs' definie dans
    la charte) pose doucement sur toute la photo, pour l'harmonie de marque et
    un meilleur contraste du texte blanc. Si 'filtre_hexs' est vide dans la
    charte, aucune teinte n'est appliquee (comportement neutre par defaut)."""
    if not hexs:
        return im.convert("RGB")
    cols = [hex_to_rgba(h)[:3] for h in hexs]
    if len(cols) == 1:
        cols = cols * 2
    n = len(cols)
    grad = Image.new("RGB", (W, H))
    px = grad.load()
    for y in range(H):
        for x in range(0, W, 4):
            t = ((x / W) + (y / H)) / 2
            seg = t * (n - 1)
            i = min(int(seg), n - 2); f = seg - i
            r = int(cols[i][0] * (1 - f) + cols[i + 1][0] * f)
            g = int(cols[i][1] * (1 - f) + cols[i + 1][1] * f)
            b = int(cols[i][2] * (1 - f) + cols[i + 1][2] * f)
            for dx in range(4):
                if x + dx < W: px[x + dx, y] = (r, g, b)
    base = im.convert("RGB")
    return Image.blend(base, grad, max(0.0, min(1.0, force)))

def scrim(im, where, strength):
    g = Image.new("L", (1, H), 0)
    for y in range(H):
        if where == "bottom": t = max(0, (y - H * 0.5) / (H * 0.5))
        else: t = max(0, (H * 0.5 - y) / (H * 0.5))
        g.putpixel((0, y), int(strength * max(0, min(1, t))))
    a = g.resize((W, H)); black = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(black, im, a)

def _is_opaque_flat_bg(im):
    """Detecte un logo dont le fond est une couleur pleine non transparente
    (ex. carre noir cuit dans le PNG), en verifiant les 4 coins."""
    if im.mode != "RGBA":
        return False
    w, h = im.size
    corners = [im.getpixel((0, 0)), im.getpixel((w - 1, 0)),
               im.getpixel((0, h - 1)), im.getpixel((w - 1, h - 1))]
    return all(c[3] >= 250 for c in corners)

def _dekey_against_black(im):
    """Deprémultiplie une image "couleur sur fond noir" pour en extraire une
    version a fond reellement transparent : alpha = max(r,g,b), puis chaque
    canal est redimensionne par rapport a ce nouvel alpha. Necessaire quand le
    logo fourni a un fond noir oppose au lieu d'un vrai canal alpha."""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            alpha = max(r, g, b)
            if alpha == 0:
                px[x, y] = (0, 0, 0, 0)
            else:
                nr = min(255, r * 255 // alpha)
                ng = min(255, g * 255 // alpha)
                nb = min(255, b * 255 // alpha)
                px[x, y] = (nr, ng, nb, alpha)
    return im

def load_logo(path):
    lg = Image.open(path).convert("RGBA")
    if _is_opaque_flat_bg(lg):
        # Fond plein oppose detecte (ex. carre noir) : on dekeye au lieu de
        # laisser un carre visible derriere le logo.
        lg = _dekey_against_black(lg)
    out = []
    for r, g, b, a in lg.getdata():
        if a < 12 and max(r, g, b) < 60: out.append((0, 0, 0, 0))
        else: out.append((r, g, b, a))
    lg.putdata(out)
    bb = lg.getbbox()
    return lg.crop(bb) if bb else lg

def place_logo(base, path, chip=False):
    """Pose le logo avec une ombre portee douce par defaut (glow flou derriere
    les traits du logo, pas un encadre). Si chip=True (zone chargee mesuree
    par analyze_creux.py), un chip sombre semi-opaque est ajoute derriere pour
    garantir la lisibilite - jamais un chip blanc plein par defaut."""
    if not path or not os.path.exists(path): return 0
    lg = load_logo(path)
    h = int(lg.height * (LOGO_W / lg.width))
    lg = lg.resize((LOGO_W, h), Image.LANCZOS)
    x = (W - LOGO_W) // 2; y = LOGO_TOP; pad = 26

    # Logo pose net : jamais de chip sombre ni d'ombre portee (rendu peu
    # flatteur sur un logo a coins colores ou fond sombre). Le voile de charte
    # et le logo suffisent. Le parametre 'chip' est conserve pour compatibilite
    # mais volontairement ignore.
    base.alpha_composite(lg, (x, y))
    return y + h + pad

def render(image, title, body, variant, logo, title_pos, body_pos, logo_chip, fonts, colors, body_bubble=True):
    title_font_path, body_font_path = fonts
    col_titre = colors["titre"]; col_bloc = colors["bloc"]; col_txt = colors["texte_bloc"]
    # Regle permanente : la slide de couverture (variant "cover") n'affiche
    # jamais de bloc de texte de corps, comme la slide de cloture. Seuls le
    # logo et le titre apparaissent ; un chiffre/fait a annoncer passe en
    # slide 2 (premier body) ou dans la legende.
    if variant == "cover":
        body = ""
    if title_pos is None:
        title_pos = "bottom" if variant == "cover" else "top"
    if body_pos is None:
        body_pos = "top" if title_pos == "bottom" else "bottom"

    im = cover_crop(Image.open(image), W, H)
    im = teinte_charte(im, colors.get("filtre_hexs", []), colors.get("filtre_force", 0.22))
    im = scrim(im, title_pos, 180)
    if body and body.strip(): im = scrim(im, body_pos, 90)
    base = im.convert("RGBA"); draw = ImageDraw.Draw(base)

    logo_bottom = 0
    if variant in ("cover", "closing") and logo:
        logo_bottom = place_logo(base, logo, chip=logo_chip)

    title = title.upper().strip()
    maxw = W - 2 * MARGIN
    start = 112 if variant == "cover" else 92
    probe = ImageFont.truetype(title_font_path, start)
    tlines = wrap(title, probe, maxw, draw)
    longest = max(tlines, key=lambda l: draw.textlength(l, font=probe)) if tlines else ""
    tf = fit_font(title_font_path, longest, maxw, start, 54)
    asc, desc = tf.getmetrics(); tlh = int((asc + desc) * 1.02)
    th = tlh * len(tlines)
    if title_pos == "top":
        ty = max(MARGIN + 54, logo_bottom + 44)
    else:
        ty = H - MARGIN - th - 64
    for ln in tlines:
        draw.text((MARGIN, ty), ln, font=tf, fill=col_titre); ty += tlh

    if body and body.strip():
        pad = 36; box_w = W - 2 * MARGIN; text_w = box_w - 2 * pad
        size = 44; bf = ImageFont.truetype(body_font_path, size)
        blines = wrap(body.strip(), bf, text_w, draw)
        while len(blines) > 3 and size > 26:
            size -= 2; bf = ImageFont.truetype(body_font_path, size)
            blines = wrap(body.strip(), bf, text_w, draw)
        basc, bdesc = bf.getmetrics(); blh = int((basc + bdesc) * 1.16)
        box_h = blh * len(blines) + 2 * pad
        x0 = MARGIN; box_w_full = W - 2 * MARGIN
        if body_pos == "bottom":
            y0 = H - MARGIN - box_h - 34
        else:
            y0 = max(MARGIN, logo_bottom + 26) if variant in ("cover", "closing") else MARGIN
        if body_bubble:
            # Bloc opaque classique (lisibilite garantie quelle que soit la photo).
            ov = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            d.rounded_rectangle([x0, y0, x0 + box_w_full, y0 + box_h], radius=30, fill=col_bloc)
            ty2 = y0 + pad
            for ln in blines:
                d.text((x0 + pad, ty2), ln, font=bf, fill=col_txt); ty2 += blh
            base.alpha_composite(ov)
        else:
            # Pas de bulle : texte pose directement sur la photo, comme le
            # titre, en s'appuyant sur le scrim deja applique a body_pos.
            ty2 = y0 + pad
            for ln in blines:
                draw.text((x0 + pad, ty2), ln, font=bf, fill=col_txt); ty2 += blh

    return base.convert("RGB")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan"); ap.add_argument("--photos", default=".")
    ap.add_argument("--out", default="slides"); ap.add_argument("--logo")
    ap.add_argument("--charte")
    ap.add_argument("--single", action="store_true")
    ap.add_argument("--image"); ap.add_argument("--title", default="")
    ap.add_argument("--body", default=""); ap.add_argument("--variant", default="body")
    ap.add_argument("--title-pos", default=None)
    ap.add_argument("--body-pos", default=None)
    ap.add_argument("--logo-chip", action="store_true")
    ap.add_argument("--no-body-bubble", action="store_true")
    ap.add_argument("--naming", default="slide")
    a = ap.parse_args()

    charte = charger_charte(a.charte)
    title_font_path = ensure_google_font(charte["police_titre"], gras=True)
    body_font_path = ensure_google_font(charte["police_corps"], gras=False)
    fonts = (title_font_path, body_font_path)
    colors = {
        "titre": hex_to_rgba(charte["couleur_titre"]),
        "bloc": hex_to_rgba(charte["couleur_bloc"]),
        "texte_bloc": hex_to_rgba(charte["couleur_texte_bloc"]),
        "filtre_hexs": charte.get("filtre_hexs", []),
        "filtre_force": charte.get("filtre_force", 0.22),
    }

    if a.single:
        out = a.out if a.out.endswith(".jpg") else a.out + ".jpg"
        render(a.image, a.title, a.body, a.variant, a.logo, a.title_pos, a.body_pos,
               a.logo_chip, fonts, colors, body_bubble=not a.no_body_bubble).save(out, "JPEG", quality=92)
        print("wrote", out); return
    os.makedirs(a.out, exist_ok=True)
    plan = json.load(open(a.plan, encoding="utf-8"))
    for s in plan["slides"]:
        img = s["image"] if os.path.isabs(s["image"]) else os.path.join(a.photos, s["image"])
        logo = a.logo if s.get("logo") else None
        fname = f"{s['n']:02d}.jpg" if a.naming == "num" else f"slide_{s['n']:02d}.jpg"
        out = os.path.join(a.out, fname)
        render(img, s.get("title", ""), s.get("body", ""), s.get("variant", "body"), logo,
               s.get("title_pos"), s.get("body_pos"), s.get("logo_chip", False), fonts, colors,
               body_bubble=s.get("body_bubble", True)).save(out, "JPEG", quality=92)
        print("wrote", out)

if __name__ == "__main__":
    main()

