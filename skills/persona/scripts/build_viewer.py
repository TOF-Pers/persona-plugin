"""Construit la fenêtre de relecture à partir d'un JSON.

Usage : python scripts/build_viewer.py viewer/relectures/<fichier>.json
Écrit <fichier>.html à côté du JSON, en reprenant le gabarit viewer/index.html.
La page est autonome (données intégrées) : elle s'ouvre par double-clic.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PANEL = os.path.join(ROOT, "panel")
TEMPLATE = os.path.join(ROOT, "viewer", "index.html")
ETATS = {"engage", "fragile", "decroche"}


def fiche(pid):
    path = os.path.join(PANEL, pid + ".md")
    if not os.path.exists(path):
        sys.exit(f"Persona inconnu : {pid} (pas de fichier panel/{pid}.md)")
    text = open(path, encoding="utf-8").read()
    get = lambda k: (re.search(rf"^{k}:\s*(.+)$", text, re.M) or [None, ""])[1].strip()
    return {"prenom": get("prenom"), "niveau": get("niveau")}


def check(d):
    errs = []
    ids = d.get("personas", [])
    for i, e in enumerate(d.get("etapes", []), 1):
        for pid in ids:
            r = e.get("reactions", {}).get(pid)
            if not r:
                errs.append(f"étape {i} : pas de réaction pour {pid}")
            elif r.get("etat") not in ETATS:
                errs.append(f"étape {i} : état invalide pour {pid} ({r.get('etat')})")
        for x in e.get("interactions", []):
            for k in ("de", "vers"):
                if x.get(k) not in ids:
                    errs.append(f"étape {i} : interaction avec {x.get(k)} hors de la liste")
    for f in d.get("frictions", []):
        for pid in f.get("touche", []):
            if pid not in ids:
                errs.append(f"friction « {f.get('titre')} » : {pid} hors de la liste")
    if errs:
        sys.exit("JSON incomplet :\n- " + "\n- ".join(errs))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = os.path.abspath(sys.argv[1])
    d = json.load(open(src, encoding="utf-8"))
    check(d)
    out_dir = os.path.dirname(src)
    img_rel = os.path.relpath(os.path.join(PANEL, "images"), out_dir).replace("\\", "/")
    view = dict(d)
    view["personas"] = {}
    for pid in d["personas"]:
        info = fiche(pid)
        info["img"] = f"{img_rel}/{pid}.png"
        view["personas"][pid] = info
    tpl = open(TEMPLATE, encoding="utf-8").read()
    data = json.dumps(view, ensure_ascii=False, indent=1).replace("</", "<\\/")
    html, n = re.subn(
        r'(<script id="data" type="application/json">).*?(</script>)',
        lambda m: m.group(1) + "\n" + data + "\n" + m.group(2),
        tpl, count=1, flags=re.S)
    if n != 1:
        sys.exit("Gabarit viewer/index.html : bloc de données introuvable")
    dest = os.path.splitext(src)[0] + ".html"
    open(dest, "w", encoding="utf-8").write(html)
    print(dest)


if __name__ == "__main__":
    main()
