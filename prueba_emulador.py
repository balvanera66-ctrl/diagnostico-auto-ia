"""Prueba el conector sin auto, contra el emulador ELM327.
1) pip install ELM327-emulator   2) en otra terminal: elm -n 35000 -s car
3) python prueba_emulador.py
"""
import json
import os

os.environ.setdefault("OBD_PORT", "socket://localhost:35000")
os.environ.setdefault("OBD_BAUD", "38400")
import obd_mcp as m

info = m.estado_conexion()
assert "Car Connected" in info["estado"], info

fallas = m.leer_codigos_falla()
assert isinstance(fallas["codigos_guardados"], list), fallas

vivo = m.leer_datos_en_vivo()
assert "RPM" in vivo, vivo

ff = m.leer_freeze_frame()

# Conteo de cruces de la sonda O2 con datos conocidos
assert m._cruces([0.1, 0.8, 0.2, 0.9, 0.85], 0.45) == 3
assert m._cruces([0.7, 0.7, 0.7], 0.45) == 0  # sonda trabada en rico
assert m._cruces([], 0.45) == 0

grab = m.grabar_datos(segundos=3, sensores=["RPM", "O2_B1S2", "O2_B1S1"])
rpm = grab["sensores"]["RPM"]
assert rpm["muestras"] > 1 and rpm["minimo"] <= rpm["promedio"] <= rpm["maximo"], grab
assert "cruces_0_45V" in grab["sensores"]["O2_B1S2"], grab
assert "O2_B1S1" in grab["no_soportados"], grab  # el emulador no tiene esa sonda
assert "error" in m.grabar_datos(segundos=1, sensores=["NO_EXISTE"])
assert m.borrar_codigos_falla()["borrado"] is False  # sin confirmar no borra

for nombre, r in [("conexion", info), ("fallas", fallas), ("en vivo", vivo), ("freeze frame", ff), ("grabacion", grab)]:
    print(f"--- {nombre}\n{json.dumps(r, indent=2, ensure_ascii=False, default=str)}")
print("OK: todas las herramientas respondieron")
