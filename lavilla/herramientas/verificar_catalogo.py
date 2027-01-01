"""Comprueba que bundles.json y mods.json coincidan: python -X utf8 lavilla/herramientas/verificar_catalogo.py"""
import json
import sys
from pathlib import Path

CATALOGO = Path(__file__).resolve().parents[1] / "catalogo"
bundles = json.loads((CATALOGO / "bundles.json").read_text(encoding="utf8"))
mods = {m["path"].split("/", 1)[1]: m for m in json.loads((CATALOGO / "mods.json").read_text(encoding="utf8"))}
errores, usados = [], set()


def resolver(prefijo, donde):
    """Cada entrada es el comienzo del nombre (los packs pueden llevar códigos de color adelante)."""
    hallados = [n for n in mods if n.startswith(prefijo) or (n.startswith("§") and prefijo in n)]
    if len(hallados) != 1:
        errores.append(f"{donde}: «{prefijo}» coincide con {len(hallados)} archivos {hallados}")
    usados.update(hallados)
    return hallados


peso = {}
for b in bundles["bundles"]:
    peso[b["id"]] = {n for p in b["archivos"] for n in resolver(p, b["id"])}
for clave in ("librerias", "sinUsar"):
    for p in bundles[clave]:
        resolver(p, clave)

ids = [b["id"] for b in bundles["bundles"]]
if len(set(ids)) != len(ids):
    errores.append("hay bundles repetidos")
for v in bundles["versiones"]:
    errores += [f"versión {v['id']}: no existe el bundle «{b}»" for b in v["bundles"] if b not in ids]
errores += [f"soloBeta: no existe el bundle «{b}»" for b in bundles["soloBeta"] if b not in ids]
if sum(bool(v.get("recomendada")) for v in bundles["versiones"]) != 1:
    errores.append("tiene que haber una sola versión recomendada")
errores += [f"sin bundle: {n}" for n in mods if n not in usados]
errores += [f"descarga fuera de Modrinth: {n}" for n, m in mods.items() if not m["url"].startswith("https://cdn.modrinth.com/")]

for v in bundles["versiones"]:
    archivos = set().union(peso["base"], *(peso.get(b, set()) for b in v["bundles"]))
    print(f"{v['nombre']:<9} {len(archivos):>3} archivos  {sum(mods[n]['size'] for n in archivos) / 1e6:6.1f} MB, sin librerías")
if errores:
    sys.exit("\n".join(["", "ERRORES", *errores]))
print(f"Catálogo bien: {len(mods)} archivos, todos asignados.")
