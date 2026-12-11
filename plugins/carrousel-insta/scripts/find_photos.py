#!/usr/bin/env python3
"""Recupere des photos CANDIDATES pour une slide et fabrique une planche de
contact, afin de CHOISIR la meilleure image en la regardant (et non au hasard).

Deux modes :
- Avec cle API (env PEXELS_API_KEY) : recherche pertinente, grand format,
  orientation au choix.  --query "river otter" [--orientation portrait]
- Sans cle : fournir des IDs Pexels trouves par recherche web.  --ids 123,456

Sortie dans --out : cand_01.jpg.. , _candidates.jpg (planche a ouvrir avec Read),
candidates.json (index -> id, page Pexels, photographe, src).
"""
import argparse, json, os, urllib.request, urllib.parse
from PIL import Image, ImageDraw

CDN = "https://images.pexels.com/photos/{id}/pexels-photo-{id}.jpeg?auto=compress&cs=tinysrgb&w=1200"
API = "https://api.pexels.com/v1/search"

PLACEHOLDER = "COLLE-TA-CLE-PEXELS-ICI"

def _read_key_file(path):
    """Renvoie la 1ere ligne utile : ignore les lignes vides, les commentaires (#)
    et le texte d'exemple. Permet d'avoir des instructions dans le fichier."""
    try:
        for line in open(path, encoding="utf-8"):
            t = line.strip()
            if not t or t.startswith("#") or t == PLACEHOLDER:
                continue
            return t
    except Exception:
        pass
    return None

def resolve_key(explicit=None):
    """Trouve la cle API Pexels sans la coller dans le chat.
    Ordre : --key-file > env PEXELS_API_KEY > pexels_key.txt (dossier courant)
    > pexels_key.txt (dossier Communication Carrousels) > ~/.carrousel_pexels_key."""
    env = os.environ.get("PEXELS_API_KEY")
    if env and env.strip():
        return env.strip()
    cands = []
    if explicit: cands.append(explicit)
    cands += ["pexels_key.txt",
              os.path.join("Communication Carrousels", "pexels_key.txt"),
              os.path.expanduser("~/.carrousel_pexels_key")]
    for c in cands:
        if c and os.path.isfile(c):
            k = _read_key_file(c)
            if k: return k
    return None

def dl(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
        f.write(r.read())

def api_search(query, n, orientation, key):
    params = {"query": query, "per_page": min(max(n, 1), 80)}
    if orientation:
        params["orientation"] = orientation
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": key, "User-Agent": "Mozilla/5.0"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    out = []
    for p in data.get("photos", []):
        out.append({"id": p["id"], "page": p["url"], "photographer": p.get("photographer"),
                    "src": (p["src"].get("large2x") or p["src"].get("large") or p["src"].get("original"))})
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query"); ap.add_argument("--ids")
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--orientation", default=None)
    ap.add_argument("--out", required=True)
    ap.add_argument("--key-file", default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    key = resolve_key(a.key_file)
    items = []
    if a.ids:
        for i in [x.strip() for x in a.ids.split(",") if x.strip()]:
            items.append({"id": i, "page": f"https://www.pexels.com/photo/{i}/",
                          "photographer": None, "src": CDN.format(id=i)})
    elif key and a.query:
        items = api_search(a.query, a.n, a.orientation, key)
    else:
        raise SystemExit("Donner --ids, ou definir PEXELS_API_KEY pour utiliser --query.")
    ok = []
    for idx, it in enumerate(items[:a.n], 1):
        p = os.path.join(a.out, f"cand_{idx:02d}.jpg")
        # Essayer d'abord l'URL CDN deterministe, puis se replier sur le champ
        # "src" renvoye par l'API si le CDN repond != 200 (ex. anciennes photos 404).
        urls = [CDN.format(id=it["id"])]
        if it.get("src") and it["src"] not in urls:
            urls.append(it["src"])
        saved = False
        for u in urls:
            try:
                dl(u, p); Image.open(p).verify(); saved = True; break
            except Exception:
                continue
        if saved:
            it["file"] = p; it["index"] = idx; ok.append(it)
    if ok:
        cols = 4; cell = 320; rows = (len(ok) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cell, rows * (cell + 30)), (238, 238, 238))
        d = ImageDraw.Draw(sheet)
        for it in ok:
            im = Image.open(it["file"]).convert("RGB"); im.thumbnail((cell - 8, cell - 8))
            i = it["index"] - 1; x = (i % cols) * cell; y = (i // cols) * (cell + 30)
            sheet.paste(im, (x + 4, y + 26))
            d.text((x + 6, y + 7), f"#{it['index']:02d}  id {it['id']}", fill=(0, 0, 0))
        sheet.save(os.path.join(a.out, "_candidates.jpg"), "JPEG", quality=88)
    json.dump(ok, open(os.path.join(a.out, "candidates.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print("candidats:", len(ok), "| planche:", os.path.join(a.out, "_candidates.jpg"))

if __name__ == "__main__":
    main()
