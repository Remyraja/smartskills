#!/usr/bin/env python3
"""Detecte les zones calmes ("creux") d'une photo, sur la geometrie reelle du
rendu (crop 1080x1350, zone de titre ~260px, zone logo ~350px si logo present),
et rend directement une decision de placement (title_pos / body_pos /
logo_chip) plutot qu'un score brut a interpreter a l'oeil.

Pourquoi : placer le texte "a l'oeil" (jugement visuel manuel) cree des
superpositions (ex. titre colle sur un visage). Un score de texture brut seul
ne suffit pas non plus : sur une quasi-egalite entre le haut et le bas (ex.
3.83 vs 3.94), le score peut basculer vers une zone en realite peu adaptee
(ex. chevelure sombre sur fond sombre = peu de bords detectes = score
"calme" a tort). Il faut donc une marge de confiance : ne devier de la
position par defaut (cover=bas, body/closing=haut) que si l'ecart entre les
deux zones est net.

Usage :
  python3 analyze_creux.py photo1.jpg cover photo2.jpg body photo3.jpg closing
  (le 2e argument de chaque paire est la variante : cover / body / closing)

Sortie JSON, une entree par photo :
{
  "photo1.jpg": {
    "scores": {"top": 5.48, "bottom": 1.5, "logo": 0.63},
    "title_pos": "bottom", "body_pos": "top", "logo_chip": false,
    "margin_applied": true
  }, ...
}
"""
import sys, json
from PIL import Image, ImageFilter

W, H = 1080, 1350
TITLE_H = 260   # 2 lignes de titre + marge
LOGO_H = 350    # logo + son ombre, zone reservee en haut si logo present
MARGIN_RATIO = 1.15  # ecart minimal (max/min) pour deroger a la position par defaut
LOGO_CHIP_THRESHOLD = 6  # score de texture au-dela duquel un chip sombre est utile sous le logo

def cover_crop(im, w, h):
    im = im.convert("RGB")
    sr = im.width / im.height; dr = w / h
    if sr > dr: nh = h; nw = int(h * sr)
    else: nw = w; nh = int(w / sr)
    im = im.resize((nw, nh), Image.LANCZOS)
    l = (nw - w) // 2; t = (nh - h) // 2
    return im.crop((l, t, l + w, t + h))

def busyness(gray_edges, box):
    crop = gray_edges.crop(box)
    hist = crop.histogram()
    total = sum(hist)
    if total == 0:
        return 0.0
    mean = sum(i * c for i, c in enumerate(hist)) / total
    return round(mean, 2)

def analyze_photo(path, has_logo):
    im = cover_crop(Image.open(path), W, H)
    edges = im.convert("L").filter(ImageFilter.FIND_EDGES)

    top_box = (0, 0, W, TITLE_H)
    bottom_box = (0, H - TITLE_H, W, H)
    scores = {
        "top": busyness(edges, top_box),
        "bottom": busyness(edges, bottom_box),
    }
    if has_logo:
        logo_box = (0, 0, W, LOGO_H)
        scores["logo"] = busyness(edges, logo_box)
    else:
        scores["logo"] = None
    return scores

def decide(scores, variant):
    top, bottom = scores["top"], scores["bottom"]
    default_title_pos = "bottom" if variant == "cover" else "top"
    lo, hi = min(top, bottom), max(top, bottom)
    ratio = (hi / lo) if lo > 0 else 999
    margin_applied = ratio >= MARGIN_RATIO
    if margin_applied:
        title_pos = "top" if top < bottom else "bottom"
    else:
        title_pos = default_title_pos
    body_pos = "bottom" if title_pos == "top" else "top"
    logo_chip = bool(scores.get("logo") is not None and scores["logo"] > LOGO_CHIP_THRESHOLD)
    return title_pos, body_pos, logo_chip, margin_applied

def main():
    args = sys.argv[1:]
    if len(args) < 2 or len(args) % 2 != 0:
        raise SystemExit(
            "Usage: python3 analyze_creux.py photo1.jpg <cover|body|closing> "
            "photo2.jpg <cover|body|closing> ..."
        )
    out = {}
    for i in range(0, len(args), 2):
        path, variant = args[i], args[i + 1]
        if variant not in ("cover", "body", "closing"):
            raise SystemExit(f"Variante invalide pour {path}: {variant!r} (attendu cover/body/closing)")
        has_logo = variant in ("cover", "closing")
        scores = analyze_photo(path, has_logo)
        title_pos, body_pos, logo_chip, margin_applied = decide(scores, variant)
        out[path] = {
            "scores": scores,
            "title_pos": title_pos,
            "body_pos": body_pos,
            "logo_chip": logo_chip,
            "margin_applied": margin_applied,
        }
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
