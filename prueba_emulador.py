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

# Adaptador que se desconecta a medio camino: python-OBD devuelve una respuesta vacía sin error
class AdaptadorCaido:
    def supports(self, cmd):
        return True

    def query(self, cmd):
        return OBDResponse()  # vacía

    def is_connected(self):
        return False


rpm_ok = OBDResponse()
rpm_ok.value, rpm_ok.messages = 800 * obd.Unit.rpm, ["simulado"]


class AdaptadorBien(AdaptadorCaido):
    def query(self, cmd):
        return rpm_ok

    def is_connected(self):
        return True


# se cae y al reconectar responde: la lectura sale bien en vez de "no soportado"
conexiones = iter([AdaptadorCaido(), AdaptadorCaido(), AdaptadorBien()])
m._conexion = lambda: next(conexiones)
assert m._leer("RPM") == 800 * obd.Unit.rpm


# se cae y no se puede reconectar: error claro en vez de datos vacíos
def _sin_adaptador():
    raise RuntimeError("No se pudo conectar al adaptador")


conexiones = iter([AdaptadorCaido(), AdaptadorCaido()])
m._conexion = lambda: next(conexiones, None) or _sin_adaptador()
try:
    m._leer("RPM")
    raise AssertionError("debió avisar que se perdió la conexión")
except RuntimeError as e:
    assert "Se perdió la conexión" in str(e), e

# reconecta pero se vuelve a caer: también error claro
m._conexion = lambda: AdaptadorCaido()
try:
    m.leer_codigos_falla()
    raise AssertionError("debió avisar que se perdió la conexión")
except RuntimeError as e:
    assert "otra vez" in str(e), e

# Respuestas crudas del adaptador, leídas con el decodificador real de python-OBD
from obd.protocols import ISO_9141_2, ISO_15765_4_11bit_500k

CAN = ISO_15765_4_11bit_500k(["7E8064100BE3FA813"])
VIEJO = ISO_9141_2(["486B104100BE3EB81100"])  # anterior a CAN


class AutoCrudo(AdaptadorBien):
    def __init__(self, protocolo, **lineas):
        self.protocolo, self.lineas = protocolo, lineas

    def query(self, cmd):
        return cmd(self.protocolo(self.lineas.get(cmd.name, "NO DATA").splitlines()))


def _con(protocolo, herramienta, *args, **lineas):
    m._conexion = lambda: AutoCrudo(protocolo, **lineas)
    try:
        return herramienta(*args)
    finally:
        m._conexion = real


# "no hay códigos" y "no respondió" no se pueden confundir
sano = _con(CAN, m.leer_codigos_falla, GET_DTC="7E8024300", GET_CURRENT_DTC="7E8024700")
assert sano["codigos_guardados"] == [] and sano["codigos_pendientes"] == [] and "aviso" not in sano, sano
con_falla = _con(CAN, m.leer_codigos_falla, GET_DTC="7E80443010171", GET_CURRENT_DTC="7E8024700")
assert con_falla["codigos_guardados"][0]["codigo"] == "P0171" and "aviso" not in con_falla, con_falla
viejo = _con(VIEJO, m.leer_codigos_falla, GET_DTC="486B104301710000000000", GET_CURRENT_DTC="486B104700000000000000")
assert viejo["codigos_guardados"][0]["codigo"] == "P0171" and viejo["codigos_pendientes"] == [], viejo
# pendientes en autos anteriores a CAN: un mensaje, y dos mensajes cuando hay más de 3 códigos
viejo = _con(VIEJO, m.leer_codigos_falla, GET_CURRENT_DTC="486B104701710000000000")
assert [c["codigo"] for c in viejo["codigos_pendientes"]] == ["P0171"], viejo
viejo = _con(VIEJO, m.leer_codigos_falla, GET_CURRENT_DTC="486B104701710300030100\n486B104704200000000000")
assert [c["codigo"] for c in viejo["codigos_pendientes"]] == ["P0171", "P0300", "P0301", "P0420"], viejo
for crudo in ("NO DATA", "CAN ERROR", "7E8037F0322"):  # 7F = la computadora rechazó el pedido
    mudo = _con(CAN, m.leer_codigos_falla, GET_DTC=crudo)
    assert mudo["codigos_guardados"] is None and mudo["codigos_pendientes"] is None and "aviso" in mudo, mudo

assert "No hay freeze frame" in _con(CAN, m.leer_freeze_frame, FREEZE_DTC="7E80441020000")["nota"]
assert _con(CAN, m.leer_freeze_frame, FREEZE_DTC="7E80441020171")["codigo_que_lo_disparo"] == "P0171"
assert "no informó" in _con(CAN, m.leer_freeze_frame)["nota"]

# Borrar: solo True si la computadora lo confirma
assert _con(CAN, m.borrar_codigos_falla, True, CLEAR_DTC="7E80144")["borrado"] is True
for crudo in ("NO DATA", "7E8037F0422"):
    assert _con(CAN, m.borrar_codigos_falla, True, CLEAR_DTC=crudo)["borrado"] is None

for nombre, r in [("conexion", info), ("fallas", fallas), ("en vivo", vivo), ("freeze frame", ff), ("grabacion", grab), ("modo 06 simulado", m06)]:
    print(f"--- {nombre}\n{json.dumps(r, indent=2, ensure_ascii=False, default=str)}")
print("OK: todas las herramientas respondieron")
