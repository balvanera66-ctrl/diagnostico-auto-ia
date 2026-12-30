"""Resume llamados a revisión y quejas de la NHTSA para un modelo, para escribir archivos de marcas/.

Uso:  python herramientas/nhtsa_resumen.py nissan versa 2012 2019
Fuente: API pública de la NHTSA (api.nhtsa.gov), datos del mercado de EE. UU.
"""
import collections
import json
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.nhtsa.gov"

sys.stdout.reconfigure(encoding="utf-8")  # en Windows, al guardar la salida en un archivo, cp1252 no puede escribir todo

# shortcut: preferir IPv4, porque en redes sin salida IPv6 cada consulta espera ~20 s antes de caer a IPv4;
# quitarlo si Python llega a probar ambas a la vez (happy eyeballs) en urllib
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: [d for d in _getaddrinfo(*a, **k) if d[0] == socket.AF_INET] or _getaddrinfo(*a, **k)


def _get(ruta, **params):
    url = f"{API}/{ruta}?{urllib.parse.urlencode(params)}"
    for intento in range(5):  # la API pública a veces tarda o corta la conexión
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "diagnostico-auto"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r).get("results", [])
        except urllib.error.HTTPError as e:
            if e.code == 400:  # la NHTSA responde 400 con "Count": 0 cuando no hay resultados
                return json.load(e).get("results", [])
            time.sleep(5 * (intento + 1))
        except (OSError, ValueError):
            time.sleep(5 * (intento + 1))
    raise RuntimeError(f"La NHTSA no respondió: {url}")


def resumen(marca, modelo, desde, hasta):
    llamados, quejas = {}, collections.Counter()
    total_quejas, incendios = 0, 0
    for anio in range(desde, hasta + 1):
        for r in _get("recalls/recallsByVehicle", make=marca, model=modelo, modelYear=anio):
            c = llamados.setdefault(r["NHTSACampaignNumber"], {
                "campania": r["NHTSACampaignNumber"], "componente": r["Component"],
                "resumen": r["Summary"], "consecuencia": r.get("Consequence", ""), "anios": []})
            c["anios"].append(anio)
        for q in _get("complaints/complaintsByVehicle", make=marca, model=modelo, modelYear=anio):
            total_quejas += 1
            incendios += bool(q.get("fire"))
            for comp in q["components"].split(","):
                quejas[comp.strip()] += 1
        time.sleep(0.2)  # cortesía con la API pública
    return {"marca": marca, "modelo": modelo, "anios": [desde, hasta], "total_quejas": total_quejas,
            "quejas_con_incendio": incendios, "quejas_por_sistema": quejas.most_common(8),
            "llamados": sorted(llamados.values(), key=lambda c: c["campania"])}


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    marca, modelo, desde, hasta = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    print(json.dumps(resumen(marca, modelo, desde, hasta), ensure_ascii=False, indent=1))
