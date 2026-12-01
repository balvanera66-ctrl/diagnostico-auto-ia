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

# Modo 06: el emulador no lo soporta, así que debe avisar en vez de fallar
assert "nota" in m.leer_pruebas_monitores()

# Modo 06 con un auto falso: cilindro 3 fallando y catalizador fuera de límite
import obd
from obd.OBDResponse import Monitor, MonitorTest, OBDResponse


def _prueba(tid, nombre, desc, valor, minimo, maximo):
    t = MonitorTest()
    t.tid, t.name, t.desc, t.value, t.min, t.max = tid, nombre, desc, valor, minimo, maximo
    return t


def _monitor(*pruebas):
    mon = Monitor()
    for p in pruebas:
        mon.add_test(p)
    r = OBDResponse()
    r.value, r.messages = mon, ["simulado"]
    return r


cuenta = obd.Unit.count
simulado = {
    "MONITOR_MISFIRE_CYLINDER_1": _monitor(_prueba(0x0B, "MISFIRE_AVERAGE", "promedio", 0 * cuenta, 0 * cuenta, 65535 * cuenta),
                                           _prueba(0x0C, "MISFIRE_COUNT", "actual", 0 * cuenta, 0 * cuenta, 65535 * cuenta)),
    "MONITOR_MISFIRE_CYLINDER_3": _monitor(_prueba(0x0B, "MISFIRE_AVERAGE", "promedio", 41 * cuenta, 0 * cuenta, 65535 * cuenta),
                                           _prueba(0x0C, "MISFIRE_COUNT", "actual", 57 * cuenta, 0 * cuenta, 65535 * cuenta)),
    "MONITOR_CATALYST_B1": _monitor(_prueba(0x91, None, None, 0.92, 0.0, 0.75)),
}


class AutoFalso:
    def supports(self, cmd):
        return cmd.name in simulado

    def query(self, cmd):
        return simulado[cmd.name]


real = m._conexion
m._conexion = lambda: AutoFalso()
m06 = m.leer_pruebas_monitores()
m._conexion = real
assert m06["fallos_por_cilindro"] == {"1": {"promedio_ultimos_10_ciclos": 0, "ciclo_actual": 0},
                                      "3": {"promedio_ultimos_10_ciclos": 41, "ciclo_actual": 57}}, m06
cat = m06["pruebas"][obd.commands.MONITOR_CATALYST_B1.desc][0]
assert cat["resultado"] == "FALLA" and cat["prueba"] == "Prueba del fabricante 0x91", m06

for nombre, r in [("conexion", info), ("fallas", fallas), ("en vivo", vivo), ("freeze frame", ff), ("grabacion", grab), ("modo 06 simulado", m06)]:
    print(f"--- {nombre}\n{json.dumps(r, indent=2, ensure_ascii=False, default=str)}")
print("OK: todas las herramientas respondieron")
