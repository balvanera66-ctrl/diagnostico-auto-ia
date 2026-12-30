"""Lista los boletines del fabricante (NHTSA) de un modelo que sirven para diagnosticar.

Uso:  python herramientas/nhtsa_boletines.py nissan versa 2012 2019 [carpeta_de_descargas]
Descarga los archivos MFR_COMMS_RECEIVED_* de la NHTSA (unos 27 MB) la primera vez y los reutiliza después.
Muestra los que mencionan códigos de falla, extensiones de garantía o fallas de motor y transmisión.
"""
import csv
import io
import pathlib
import re
import sys
import urllib.request
import zipfile

import nhtsa_resumen  # noqa: F401  aplica la preferencia por IPv4 y la salida en UTF-8

BASE = "https://static.nhtsa.gov/odi/ffdd/tsbs/MFR_COMMS_RECEIVED_{}.zip"
PERIODOS = ["2010-2014", "2015-2019", "2020-2024", "2025-2026"]
CLAVE = re.compile(r"\bP[0-3]\d{3}\b|WARRANTY|SPECIAL COVERAGE|EXTEN|STALL|MISFIRE|CVT|TRANSMISSION|"
                   r"SHUDDER|JUDDER|OIL CONSUMPTION|CHECK ENGINE|\bMIL\b|NO START|HARD START|ROUGH IDLE", re.I)


def _archivo(periodo, carpeta):
    destino = carpeta / f"MFR_COMMS_RECEIVED_{periodo}.zip"
    if not destino.exists():
        req = urllib.request.Request(BASE.format(periodo), headers={"User-Agent": "diagnostico-auto"})
        with urllib.request.urlopen(req, timeout=300) as r:
            destino.write_bytes(r.read())
    return destino


def boletines(marca, modelo, desde, hasta, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    encontrados = {}
    for periodo in PERIODOS:
        with zipfile.ZipFile(_archivo(periodo, carpeta)) as z:
            for nombre in z.namelist():
                with io.TextIOWrapper(z.open(nombre), encoding="utf-8", errors="replace", newline="") as fh:
                    for fila in csv.DictReader(fh):
                        if fila["Make"].strip().upper() != marca or fila["Model"].strip().upper() != modelo:
                            continue
                        anios = [int(a) for a in re.findall(r"\d{4}", fila["Model Year"]) if desde <= int(a) <= hasta]
                        resumen = " ".join(fila["Concise Summary"].split())
                        if anios and CLAVE.search(resumen):
                            b = encontrados.setdefault(fila["TSB/Document ID"], {"anios": set(), "resumen": resumen})
                            b["anios"].update(anios)
    return encontrados


if __name__ == "__main__":
    if len(sys.argv) not in (5, 6):
        sys.exit(__doc__)
    carpeta = pathlib.Path(sys.argv[5] if len(sys.argv) == 6 else "nhtsa_descargas")
    res = boletines(sys.argv[1].upper(), sys.argv[2].upper(), int(sys.argv[3]), int(sys.argv[4]), carpeta)
    for num, b in sorted(res.items()):
        print(f"[F20: {num}] {min(b['anios'])}-{max(b['anios'])}: {b['resumen'][:500]}\n")
    print(f"{len(res)} boletines relevantes", file=sys.stderr)
