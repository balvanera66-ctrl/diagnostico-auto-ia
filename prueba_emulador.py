"""Prueba el conector sin auto, contra el emulador ELM327.
1) pip install "obd==0.7.3" "mcp>=2.0,<3" ELM327-emulator   2) en otra terminal: elm -n 35000 -s car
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
    raise m.ToolError("No se pudo conectar al adaptador")


conexiones = iter([AdaptadorCaido(), AdaptadorCaido()])
m._conexion = lambda: next(conexiones, None) or _sin_adaptador()
try:
    m._leer("RPM")
    raise AssertionError("debió avisar que se perdió la conexión")
except m.ToolError as e:
    assert "Se perdió la conexión" in str(e), e

# reconecta pero se vuelve a caer: también error claro
m._conexion = lambda: AdaptadorCaido()
try:
    m.leer_codigos_falla()
    raise AssertionError("debió avisar que se perdió la conexión")
except m.ToolError as e:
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

# Adaptador clon que omite el byte de control final (respuestas reales de un Chevrolet Tracker 2002)
CLON = ISO_9141_2(["486B014100BFBFB990"])
clon = _con(CLON, m.leer_codigos_falla, STATUS="486B0141010007E5A5")
assert clon["cantidad_codigos"] == 0 and clon["luz_check_engine"] is False, clon
assert {n for n, e in clon["monitores"].items() if e == "INCOMPLETO"} == {
    "CATALYST_MONITORING", "EVAPORATIVE_SYSTEM_MONITORING", "OXYGEN_SENSOR_MONITORING", "EGR_VVT_SYSTEM_MONITORING"}, clon
clon = _con(CLON, m.leer_datos_en_vivo, COOLANT_TEMP="486B01410550", RPM="486B01410C10CC", INTAKE_PRESSURE="486B01410B1C")
assert clon["COOLANT_TEMP"].startswith("40 ") and clon["RPM"].startswith("1075.0 "), clon
assert clon["INTAKE_PRESSURE"].startswith("28 "), clon
clon = _con(CLON, m.leer_codigos_falla, GET_DTC="486B0143017100000000")
assert [c["codigo"] for c in clon["codigos_guardados"]] == ["P0171"], clon
# con byte de control todo sigue igual
normal = _con(VIEJO, m.leer_datos_en_vivo, COOLANT_TEMP="486B1041055059")
assert normal["COOLANT_TEMP"].startswith("40 "), normal

# Borrar: solo True si la computadora lo confirma
assert _con(CAN, m.borrar_codigos_falla, True, CLEAR_DTC="7E80144")["borrado"] is True
for crudo in ("NO DATA", "7E8037F0422"):
    assert _con(CAN, m.borrar_codigos_falla, True, CLEAR_DTC=crudo)["borrado"] is None

# Conexión: cada fallo se explica distinto, y el puerto se cierra para poder reintentar
from types import SimpleNamespace
from obd import OBDStatus


modo_rapido = []  # cómo quedó cada conexión lograda


def _puerto(nombre, desc="", vid=None, hwid=""):
    return SimpleNamespace(device=nombre, description=desc, vid=vid, hwid=hwid)


def _probar_conexion(puerto, en_pc, estados, abre=True, rapido=True):
    """Conecta con puertos simulados. Devuelve (mensaje de error o None, puertos probados, puertos cerrados)."""
    probados, cerrados = [], []

    class ObdFalso:
        def __init__(self, p, **_):
            self.p, self.fast = p, True
            probados.append(p)

        def status(self):
            return estados.get(self.p, OBDStatus.NOT_CONNECTED)

        def is_connected(self):
            return self.status() == OBDStatus.CAR_CONNECTED

        def query(self, cmd):  # un clon no contesta los pedidos del modo rápido
            return rpm_ok if rapido or not self.fast else OBDResponse()

        def close(self):
            cerrados.append(self.p)

    antes = m._conn, obd.OBD, m.comports, m.try_port, os.environ["OBD_PORT"]
    m._conn, obd.OBD, m.comports, m.try_port = None, ObdFalso, lambda: en_pc, lambda p: abre
    os.environ["OBD_PORT"] = puerto
    try:
        modo_rapido.append(m._conexion().fast)
        return None, probados, cerrados
    except m.ToolError as e:
        assert m._conn is None
        return str(e), probados, cerrados
    finally:
        m._conn, obd.OBD, m.comports, m.try_port, os.environ["OBD_PORT"] = antes


entrada = _puerto("COM5", "Bluetooth", hwid=r"BTHENUM\{00001101-0000-1000-8000-00805F9B34FB}_LOCALMFG&0000\7&1&0&000000000000_00000000")
salida = _puerto("COM6", "Bluetooth", hwid=r"BTHENUM\{00001101-0000-1000-8000-00805F9B34FB}_LOCALMFG&0002\7&1&0&001DA5681234_C00000000")
otro, usb = _puerto("COM1", "Puerto de comunicaciones"), _puerto("COM7", "USB-SERIAL CH340", vid=0x1A86)

# la búsqueda sigue si un puerto no es el adaptador, y empieza por los más probables
msj, probados, _ = _probar_conexion("", [otro, entrada, salida, usb], {"COM6": OBDStatus.CAR_CONNECTED})
assert msj is None and probados == ["COM7", "COM6"], (msj, probados)
msj, probados, _ = _probar_conexion("", [entrada, otro], {})
assert probados == ["COM1", "COM5"] and "COM1 (Puerto de comunicaciones)" in msj, (msj, probados)
assert "ningún puerto" in _probar_conexion("", [], {})[0]
# puerto fijo: no existe, no abre, no contesta
msj = _probar_conexion("COM3", [usb], {})[0]
assert "COM3 no existe" in msj and "COM7 (USB-SERIAL CH340)" in msj, msj
assert "no se pudo abrir" in _probar_conexion("com7", [usb], {}, abre=False)[0]
assert "no contesta" in _probar_conexion("COM7", [usb], {})[0]
assert "WiFi" in _probar_conexion("socket://192.168.0.10:35000", [], {})[0]
# modo rápido de python-OBD: se queda si el adaptador lo entiende y se apaga si no
for rapido in (True, False):
    _probar_conexion("COM7", [usb], {"COM7": OBDStatus.CAR_CONNECTED}, rapido=rapido)
    assert modo_rapido[-1] is rapido, modo_rapido
# el adaptador responde pero el auto no
msj, _, cerrados = _probar_conexion("COM7", [usb], {"COM7": OBDStatus.ELM_CONNECTED})
assert "no recibe corriente" in msj and cerrados == ["COM7"], msj
msj, _, cerrados = _probar_conexion("COM7", [usb], {"COM7": OBDStatus.OBD_CONNECTED})
assert "llave en ON" in msj and cerrados == ["COM7"], msj

# La explicación tiene que llegar a Claude: se comprueba con un cliente MCP
import asyncio
from mcp import Client


async def _error_que_ve_claude():
    async with Client(m.mcp) as cliente:
        return await cliente.call_tool("estado_conexion", {})


antes = m._conn, m.comports, os.environ["OBD_PORT"]
m._conn, m.comports, os.environ["OBD_PORT"] = None, lambda: [], ""
r = asyncio.run(_error_que_ve_claude())
m._conn, m.comports, os.environ["OBD_PORT"] = antes
assert r.is_error and "ningún puerto" in r.content[0].text, r

for nombre, r in [("conexion", info), ("fallas", fallas), ("en vivo", vivo), ("freeze frame", ff), ("grabacion", grab), ("modo 06 simulado", m06)]:
    print(f"--- {nombre}\n{json.dumps(r, indent=2, ensure_ascii=False, default=str)}")
print("OK: todas las herramientas respondieron")
