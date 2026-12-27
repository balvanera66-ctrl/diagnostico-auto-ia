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
assert set(vivo) - set(m.SENSORES) and not any(n.startswith(("PIDS_", "STATUS")) for n in vivo), vivo  # lee todos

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
assert m._aviso_o2("O2_B1S1", 3.5) and not m._aviso_o2("O2_B1S1", 8) and not m._aviso_o2("RPM", 1)
assert "error" in m.grabar_datos(segundos=1, sensores=["NO_EXISTE"])
assert m.borrar_codigos_falla()["borrado"] is False  # sin confirmar no borra

# Modo 06: el emulador no lo soporta, así que debe avisar en vez de fallar
assert "nota" in m.leer_pruebas_monitores()

# Escaneo de módulos de punta a punta; después el adaptador queda como estaba
_leer = m._leer
m._leer = lambda n: None if n == "SPEED" else _leer(n)  # el auto del emulador va a 10 km/h
otros = m.escanear_modulos()
m._leer = _leer
assert "modulos" in otros, otros
assert "RPM" in m.leer_datos_en_vivo() and m.leer_codigos_falla()["cantidad_codigos"] == fallas["cantidad_codigos"]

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

    def query(self, cmd, force=False):
        return simulado[cmd.name]

    def protocol_id(self):
        return "6"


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

    def query(self, cmd, force=False):
        return OBDResponse()  # vacía

    def is_connected(self):
        return False


rpm_ok = OBDResponse()
rpm_ok.value, rpm_ok.messages = 800 * obd.Unit.rpm, ["simulado"]


class AdaptadorBien(AdaptadorCaido):
    def query(self, cmd, force=False):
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
    pedidos = []

    def __init__(self, protocolo, **lineas):
        self.protocolo, self.lineas = protocolo, lineas

    def query(self, cmd, force=False):
        self.pedidos.append(cmd.command)
        return cmd(self.protocolo(self.lineas.get(cmd.name, "NO DATA").splitlines()))

    def protocol_id(self):
        return self.protocolo.ELM_ID

    def protocol_name(self):
        return self.protocolo.ELM_NAME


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
# anterior a CAN: con el contador en 0 no manda la lista; los pendientes siguen sin confirmarse
clon = _con(CLON, m.leer_codigos_falla, STATUS="486B0141010007E5A5")
assert clon["codigos_guardados"] == [] and clon["codigos_pendientes"] is None and "pendientes" in clon["aviso"], clon
clon = _con(CLON, m.leer_codigos_falla, STATUS="486B0141018107E5A5")  # el contador dice 1: falta la lista
assert clon["codigos_guardados"] is None and "NO significa" in clon["aviso"], clon
# anterior a CAN: el freeze frame se pide con número de cuadro, y la respuesta lo repite
AutoCrudo.pedidos.clear()
assert "No hay freeze frame" in _con(CLON, m.leer_freeze_frame, DTC_FREEZE_DTC="486B014202000000")["nota"]
assert AutoCrudo.pedidos == [b"020200"], AutoCrudo.pedidos
clon = _con(CLON, m.leer_freeze_frame, DTC_FREEZE_DTC="486B014202000133", DTC_COOLANT_TEMP="486B0142050078")
assert clon["codigo_que_lo_disparo"] == "P0133" and clon["COOLANT_TEMP"].startswith("80 "), clon
# anterior a CAN: modo 06 con el valor y un solo límite por componente (bit 7 = el límite es mínimo)
clon = _con(CLON, m.leer_pruebas_monitores, MODO06_00="486B014600FF00000001", MODO06_20="486B014620FF00000001",
            MODO06_40="486B014640FF01000100", MODO06_48="NO DATA",
            MODO06_58="486B0146588038002300\n486B014658013900C800\n486B0146580232003200")
assert [(t["valor"], t["minimo"], t["maximo"], t["resultado"]) for t in clon["pruebas"]["Prueba del fabricante 0x58"]] == [
    ("14336", "8960", None, "pasa"), ("14592", None, "51200", "pasa"), ("12800", None, "12800", "pasa")], clon
assert clon["sin_resultado"] == ["0x48"], clon  # la computadora la anuncia, pero todavía no la corrió
clon = _con(VIEJO, m.leer_pruebas_monitores, MODO06_00="486B104600FF8000000000", MODO06_01="486B1046018010002300AA\n486B104601023300320000")
assert [t["resultado"] for t in clon["pruebas"]["Prueba del fabricante 0x01"]] == ["FALLA", "FALLA"], clon
assert "nota" in _con(CLON, m.leer_pruebas_monitores)
# con byte de control todo sigue igual
normal = _con(VIEJO, m.leer_datos_en_vivo, COOLANT_TEMP="486B1041055059")
assert normal["COOLANT_TEMP"].startswith("40 "), normal

# códigos permanentes (modo 0A): solo en CAN, y solo si el auto contesta
can = _con(CAN, m.leer_codigos_falla, GET_DTC="7E8024300", GET_PERMANENT_DTC="7E8044A010420")
assert can["codigos_permanentes"][0]["codigo"] == "P0420", can
assert "codigos_permanentes" not in _con(CAN, m.leer_codigos_falla, GET_DTC="7E8024300")

# Otros módulos: un ELM327 falso que contesta según el destino elegido con ATSH
def _elm(respuestas, pedidos, elige=True):
    estado = {"destino": "7DF"}

    def enviar(cmd):
        pedidos.append(cmd)
        if cmd.startswith("ATSH"):
            if not elige:
                return ["?"]
            estado["destino"] = cmd[4:]
        if cmd.startswith("AT"):
            return ["OK"]
        r = respuestas.get((estado["destino"], cmd), "NO DATA")
        if "ATFCSM1" in pedidos:  # con control de flujo llega el mensaje entero
            r = respuestas.get((estado["destino"], cmd, "completo"), r)
        return r.split("|")
    return enviar


pedidos = []
mods = m._modulos_can(_elm({
    ("7E0", "19020D"): "7E8 03 59 02 0D",                                   # motor sin códigos
    ("760", "19020D"): "768 03 7F 19 78|768 07 59 02 0D 40 35 1F 09",       # "espera" y luego C0035
    ("7B0", "19020D"): "7B8 10 0B 59 02 0D 90 01 11",                       # largo: hace falta control de flujo
    ("7B0", "19020D", "completo"): "7B8 10 0B 59 02 0D 90 01 11|7B8 21 08 C1 00 00 04 00 00",
    ("720", "19020D"): "728 03 7F 19 11", ("720", "1800FF00"): "728 05 58 01 91 23 E0",  # KWP: B1123
    ("740", "19020D"): "748 03 7F 19 11", ("740", "1800FF00"): "748 03 7F 18 11",        # no deja leer
}, pedidos), False)
mods = {x["direccion"]: x for x in mods}
assert set(mods) == {"7E0", "760", "7B0", "720", "740"}, mods
assert mods["7E0"]["codigos"] == [] and mods["7E0"]["modulo"] == "motor", mods
assert mods["760"]["codigos"] == [{"codigo": "C0035-1F", "estado": ["presente ahora", "confirmado"]}], mods
assert [c["codigo"] for c in mods["7B0"]["codigos"]] == ["B1001-11", "U0100-00"], mods
assert mods["720"]["codigos"][0]["codigo"] == "B1123" and mods["740"]["codigos"] is None, mods
cortada = m._modulos_can(_elm({("7B0", "19020D"): "7B8 10 0B 59 02 0D 90 01 11"}, []), False)
assert "incompleta" in cortada[0]["aviso"], cortada  # una lista a medias no puede pasar por completa
# solo lectura: nada de borrar (04, 14), escribir, reiniciar ni cambiar de sesión
assert {c for c in pedidos if not c.startswith("AT")} == {"19020D", "1800FF00"}, set(pedidos)
mods = m._modulos_can(_elm({("DA28F1", "19020D"): "18DAF128 07 59 02 0D 40 35 00 08"}, []), True)
assert [(x["direccion"], x["codigos"][0]["codigo"]) for x in mods] == [("28", "C0035-00")], mods
# clon que rechaza ATSH (respuestas reales de un Ford Figo 2016): todo le llega a la dirección general y contesta
# el motor. Salía el mismo código en 107 módulos falsos; tiene que salir una vez, como motor y con aviso
pedidos = []
mods = m._modulos_can(_elm({("7DF", "19020D"): "7E9 03 59 02 FF|7E8 07 59 02 FF 11 5E 00 68"}, pedidos, elige=False), False)
assert [(x["modulo"], [c["codigo"] for c in x["codigos"]]) for x in mods] == [("motor", ["P115e-00"])], mods
assert "no deja elegir" in mods[0]["aviso"] and pedidos.count("19020D") == 1, (mods, pedidos)
mudo_sin_elegir = m._modulos_can(_elm({}, [], elige=False), False)
assert mudo_sin_elegir[0]["codigos"] is None and "no deja elegir" in mudo_sin_elegir[0]["aviso"], mudo_sin_elegir
pedidos = []
mods = m._modulos_vpw(_elm({("6C28F1", "19D2FF00"): "6CF128594035A1FF|6CF1285900000000"}, pedidos))
assert [(x["modulo"], [c["codigo"] for c in x["codigos"]]) for x in mods] == [("ABS", ["C0035"])], mods
assert {c for c in pedidos if not c.startswith("AT")} == {"19D2FF00"}
# protocolos sin método público, y auto en movimiento
assert "transmisión" in _con(CLON, m.escanear_modulos)["nota"]
try:
    _con(CAN, m.escanear_modulos, SPEED="7E803410D28")
    raise AssertionError("debió negarse con el auto en movimiento")
except m.ToolError as e:
    assert "movimiento" in str(e), e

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

        def query(self, cmd, force=False):  # un clon no contesta los pedidos del modo rápido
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
# al reconectar, Bluetooth tarda en soltar el puerto: se intenta dos veces (la primera conexión, una sola)
probados = []


def _abrir_falso(p, espera):
    probados.append(p)
    return SimpleNamespace(is_connected=lambda: len(probados) == 2, status=lambda: OBDStatus.NOT_CONNECTED,
                           close=lambda: None, query=lambda cmd: rpm_ok, fast=True)


antes = m._conn, m._abrir, m.time.sleep, os.environ["OBD_PORT"]
m._conn, m._abrir, m.time.sleep, os.environ["OBD_PORT"] = SimpleNamespace(is_connected=lambda: False, close=lambda: None), _abrir_falso, lambda s: None, "COM5"
try:
    m._conexion()
finally:
    m._conn, m._abrir, m.time.sleep, os.environ["OBD_PORT"] = antes
assert probados == ["COM5", "COM5"], probados
# el adaptador responde pero el auto no
msj, _, cerrados = _probar_conexion("COM7", [usb], {"COM7": OBDStatus.ELM_CONNECTED})
assert "no recibe corriente" in msj and cerrados == ["COM7"], msj
msj, _, cerrados = _probar_conexion("COM7", [usb], {"COM7": OBDStatus.OBD_CONNECTED})
assert "llave en ON" in msj and cerrados == ["COM7"], msj

# Adaptador que se queda mudo (le pasó a un clon Bluetooth): se detecta en una espera, se reconecta y se repite
import socketserver
import threading
import time

mudo = threading.Event()
recibidos, perder = [], {}  # perder: pedido -> cuáles de sus veces se quedan sin respuesta


class ElmFalso(socketserver.StreamRequestHandler):
    def handle(self):
        mudo.clear()  # revive al reconectar
        pedido = b""
        while b := self.request.recv(1):
            if b != b"\r":
                pedido += b
                continue
            p, pedido = pedido.decode().replace(" ", ""), b""
            recibidos.append(p)
            if mudo.is_set():
                continue
            if recibidos.count(p) in perder.get(p, ()):
                self.request.sendall((b"UNABLE TO CONNECT" if (p, recibidos.count(p)) == ("0100", 1) else b"NO DATA") + b"\r\r>")
                continue
            fijas = {"ATZ": "ELM327 v1.5", "ATRV": "12.5V", "ATDPN": "A6"}
            r = fijas.get(p) or ("OK" if p.startswith("AT") else "7E8064100BE3FA811" if p.startswith("0100")
                                 else "7E804410C0C80" if p.startswith("010C") else "NO DATA")
            self.request.sendall(r.encode() + b"\r\r>")


servidor = socketserver.ThreadingTCPServer(("127.0.0.1", 0), ElmFalso)
servidor.daemon_threads = True
threading.Thread(target=servidor.serve_forever, daemon=True).start()
antes = m._conn, os.environ["OBD_PORT"]
m._conn, os.environ["OBD_PORT"] = None, f"socket://127.0.0.1:{servidor.server_address[1]}"
try:
    # un clon contesta a veces NO DATA a un pedido válido. Las tres primeras 0100 buscan el protocolo (sin respuesta,
    # no conectaba o no reconocía al motor) y las siguientes son la lista de sensores (si se perdía, desaparecían todos)
    perder.update({"0100": [1, 2, 4, 5], "010C": [1, 2], "04": [1]})
    assert m._leer("RPM").magnitude == 800
    assert recibidos.count("010C") == 3, recibidos
    m._consultar(obd.commands.CLEAR_DTC)
    assert recibidos.count("04") == 1, "borrar no se repite solo"
    perder.clear()
    trabada = m._conn
    trabada.interface._ELM327__port.timeout = 0.5  # python-OBD usa 10 s
    mudo.set()
    assert m._consultar(obd.commands.RPM).value.magnitude == 800, "debió reconectar y repetir"
    assert m._conn is not trabada
    # el escaneo de módulos se corta al quedar mudo, en vez de seguir con las 128 direcciones
    m._conn.interface._ELM327__port.timeout = 0.5
    mudo.set()
    inicio = time.monotonic()
    leer, m._leer = m._leer, lambda n: None
    try:
        m.escanear_modulos()
        raise AssertionError("debió avisar que se perdió la conexión")
    except m.ToolError as e:
        assert "Se perdió la conexión" in str(e) and time.monotonic() - inicio < 10, e
    finally:
        m._leer = leer
finally:
    m._conn.close()
    m._conn, os.environ["OBD_PORT"] = antes
    servidor.shutdown()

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

for nombre, r in [("conexion", info), ("fallas", fallas), ("en vivo", vivo), ("freeze frame", ff), ("grabacion", grab), ("modulos", otros), ("modo 06 simulado", m06)]:
    print(f"--- {nombre}\n{json.dumps(r, indent=2, ensure_ascii=False, default=str)}")
print("OK: todas las herramientas respondieron")
