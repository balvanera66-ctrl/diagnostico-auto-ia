# /// script
# requires-python = ">=3.10"
# dependencies = ["obd==0.7.3", "mcp>=2.0,<3"]  # obd fijo: el conector corrige fallos de esa versión
# ///
"""Conector MCP para leer la computadora del auto con un adaptador OBD2 ELM327.

Puerto: variable de entorno OBD_PORT (ej. COM3, o socket://localhost:35000 para el emulador).
Si no se define, se prueban los puertos de la PC, primero los más probables.
OBD_BAUD (opcional): velocidad fija, ej. 38400, si la autodetección falla.
"""
import os
import time

import obd
from obd import ECU, OBDCommand, OBDStatus
from obd.OBDResponse import StatusTest
from obd.protocols.protocol_legacy import LegacyProtocol
from obd.utils import try_port
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError  # el SDK le oculta a Claude el texto de cualquier otro error
from serial.tools.list_ports import comports

mcp = MCPServer("diagnostico-obd")
_conn = None
ANTERIORES_A_CAN = {"1", "2", "3", "4", "5"}  # J1850, ISO 9141-2 y KWP, según el número de protocolo del ELM327

_parse_legacy = LegacyProtocol.parse_message


def _parse_con_pendientes(self, message):
    """En autos anteriores a CAN, python-OBD 0.7.3 alinea los códigos guardados (0x43) pero no los
    pendientes (0x47): un P0171 pendiente salía como C3100. Aquí se alinean igual.
    Tampoco quita el número de cuadro del freeze frame (0x42) y descarta el modo 06 (0x46) de varias líneas."""
    modos = {f.data[0] for f in message.frames}
    if modos == {0x46}:
        message.data = message.frames[0].data  # cada línea es una prueba: se leen de message.frames
        return True
    if modos == {0x42} and len(message.frames) == 1:
        d = message.frames[0].data
        message.data = d[:2] + d[3:]
        return True
    if modos != {0x47}:
        return _parse_legacy(self, message)
    message.data = bytearray([0x47, 0x00])  # modo + byte de cantidad, como en CAN
    for f in message.frames:
        message.data += f.data[1:]
    return True


LegacyProtocol.parse_message = _parse_con_pendientes

_parse_frame_legacy = LegacyProtocol.parse_frame


def _parse_sin_control(self, frame):
    """Algunos clones omiten el byte de control final en autos anteriores a CAN, y python-OBD, que siempre
    quita el último byte, borraba un dato real (40 °C salía como -40 °C). La respuesta a 0100, con la que
    empieza toda conexión, tiene largo fijo: 9 bytes en lugar de 10 indica que falta el de control."""
    if frame.raw[6:10] == "4100":
        self.sin_control = len(frame.raw) == 18
    if self.sin_control:
        frame.raw += "00"  # relleno que python-OBD quita
    return _parse_frame_legacy(self, frame)


LegacyProtocol.sin_control = False
LegacyProtocol.parse_frame = _parse_sin_control

# Sensores que más sirven para diagnosticar; solo se leen los que el auto soporta.
SENSORES = [
    "RPM", "SPEED", "COOLANT_TEMP", "INTAKE_TEMP", "ENGINE_LOAD", "THROTTLE_POS",
    "MAF", "INTAKE_PRESSURE", "TIMING_ADVANCE",
    "SHORT_FUEL_TRIM_1", "LONG_FUEL_TRIM_1", "SHORT_FUEL_TRIM_2", "LONG_FUEL_TRIM_2",
    "O2_B1S1", "O2_B1S2", "O2_B2S1", "O2_B2S2",
    "FUEL_STATUS", "FUEL_LEVEL", "FUEL_PRESSURE", "CONTROL_MODULE_VOLTAGE",
    "RUN_TIME", "DISTANCE_W_MIL", "DISTANCE_SINCE_DTC_CLEAR", "CATALYST_TEMP_B1S1",
    "OIL_TEMP", "FUEL_RAIL_PRESSURE_DIRECT", "FUEL_RAIL_PRESSURE_VAC",
    "BAROMETRIC_PRESSURE", "AMBIANT_AIR_TEMP", "WARMUPS_SINCE_DTC_CLEAR",
]


CHIPS_USB = {0x1A86, 0x10C4, 0x0403, 0x067B}  # CH340, CP210x, FTDI y PL2303: los de los cables ELM327


def _prioridad(p):
    """Orden para buscar el adaptador: USB conocido, Bluetooth de salida, otros y Bluetooth de entrada."""
    if p.vid in CHIPS_USB:
        return 0
    if "BTHENUM" in p.hwid:  # Windows crea dos puertos por equipo; el de entrada tiene la dirección en ceros
        return 3 if "&000000000000" in p.hwid else 1
    return 2


def _abrir(puerto, espera):
    baud = os.environ.get("OBD_BAUD")  # vacío = autodetectar; el emulador (socket://) necesita 38400
    return obd.OBD(puerto, baudrate=int(baud) if baud else None, timeout=espera)


def _por_que_no_conecta(puerto, estado, puertos):
    """Explica el fallo según hasta dónde llegó la conexión."""
    if estado == OBDStatus.OBD_CONNECTED:
        return (f"El adaptador ({puerto}) funciona y recibe corriente del auto, pero la computadora del auto no contesta. "
                "Pon la llave en ON o enciende el motor y repite. Si sigue igual, puede ser un auto sin OBD2 "
                "o un adaptador clon que no maneja su protocolo.")
    if estado == OBDStatus.ELM_CONNECTED:
        return (f"El adaptador ({puerto}) contesta, pero no recibe corriente del auto. "
                "Empújalo bien en el puerto OBD2. Si sigue igual, revisa el fusible del encendedor o de accesorios.")
    vistos = ", ".join(f"{p.device} ({p.description})" for p in puertos) or "ninguno"
    if not puerto:
        if not puertos:
            return ("No veo ningún puerto serie en esta PC. Si el adaptador es USB, enchúfalo o instala su controlador "
                    "(muchos usan CH340). Si es Bluetooth, emparéjalo primero. "
                    "Si es WiFi, hay que poner su dirección en OBD_PORT, por ejemplo socket://192.168.0.10:35000.")
        return (f"Ningún puerto contestó como un ELM327. Puertos de esta PC: {vistos}. "
                "Revisa que el adaptador esté enchufado al auto y con la luz encendida, y que ninguna otra app lo use. "
                "Si es WiFi, hay que poner su dirección en OBD_PORT.")
    if "://" in puerto:
        return (f"No hay respuesta en {puerto}. Si el adaptador es WiFi, conecta esta PC a la red del adaptador "
                "y revisa la dirección y el puerto.")
    existe = puerto.upper() in (p.device.upper() for p in puertos) or (puerto.startswith("/") and os.path.exists(puerto))
    if not existe:
        return (f"El puerto {puerto} no existe en esta PC. Puertos que sí hay: {vistos}. "
                "Corrige OBD_PORT, o déjalo vacío para buscar el adaptador solo.")
    if not try_port(puerto):
        return (f"El puerto {puerto} existe, pero no se pudo abrir. Cierra otras apps que lo usen (Torque, ScanMaster). "
                "Si es Bluetooth, revisa que el adaptador esté encendido y cerca. En Linux, revisa los permisos del puerto.")
    return (f"El puerto {puerto} abre, pero no contesta un ELM327. Puede ser otro aparato (puertos de esta PC: {vistos}), "
            "el adaptador sin corriente, o una velocidad distinta: prueba OBD_BAUD en 38400 o 115200.")


def _conexion():
    global _conn
    if _conn is not None and _conn.is_connected():
        return _conn
    reconectando = _conn is not None
    if _conn is not None:
        _conn.close()
        _conn = None
    fijo = os.environ.get("OBD_PORT") or None
    puertos = sorted(comports(), key=_prioridad)
    # Se recorren aquí porque la búsqueda de python-OBD 0.7.3 se queda con el primer puerto, aunque no sea el adaptador.
    # Al buscar se espera menos por puerto: uno que no contesta tarda 6 velocidades x la espera.
    estado, puerto = OBDStatus.NOT_CONNECTED, fijo
    lista = [fijo] if fijo else [p.device for p in puertos]
    for i, p in enumerate(lista * 2 if reconectando else lista):
        if i == len(lista):
            time.sleep(3)  # tras un corte, Windows tarda unos segundos en soltar el puerto Bluetooth
        c = _abrir(p, 5 if fijo else 2)
        if c.is_connected():
            # python-OBD acelera las consultas repetidas agregándoles un dígito, y algunos clones no lo entienden:
            # cada sensor respondía solo la primera vez. PIDS_A ya se pidió al conectar, así que esta es repetida.
            if c.query(obd.commands.PIDS_A).is_null():
                c.fast = False
            _conn = c
            return _conn
        estado = c.status()
        c.close()  # si queda abierto, el siguiente intento encuentra el puerto ocupado
        if estado != OBDStatus.NOT_CONNECTED:  # es el adaptador; el problema está en el auto
            puerto = p
            break
    raise ToolError("No se pudo conectar. " + _por_que_no_conecta(puerto, estado, puertos))


def _consultar(cmd):
    """Consulta al auto. python-OBD no lanza error si el adaptador se desconecta a medio camino:
    devuelve una respuesta vacía, que se confundiría con "sin códigos" o "no soportado".
    Por eso, si la respuesta viene vacía y se perdió la conexión, reconecta una vez y repite."""
    c = _conexion()
    if cmd.mode == 2 and c.protocol_id() in ANTERIORES_A_CAN:
        cmd = cmd.clone()
        cmd.command += b"00"  # estos autos exigen el número de cuadro
    # force: quien llama ya revisó si el auto lo soporta, y hay datos que contesta sin anunciarlos
    r = c.query(cmd, force=True)
    if r.is_null() and not c.is_connected():
        try:
            c = _conexion()
        except ToolError as e:
            raise ToolError(f"Se perdió la conexión con el adaptador a medio camino. {e}") from e
        r = c.query(cmd, force=True)
        if r.is_null() and not c.is_connected():
            raise ToolError("Se perdió la conexión con el adaptador otra vez al repetir la lectura. "
                               "Revisa que el adaptador esté bien enchufado y no se mueva; "
                               "si es WiFi o Bluetooth, acércate al auto.")
    return r


def _leer(nombre):
    cmd = obd.commands[nombre]
    if not _conexion().supports(cmd):
        return None
    r = _consultar(cmd)
    return None if r.is_null() else r.value


def _respondio(r, modo):
    """True si la computadora aceptó el pedido (contesta con modo + 0x40).
    python-OBD convierte un "NO DATA" o un rechazo en una lista vacía, igual que si no hubiera códigos."""
    return any(msg.data[:1] == bytes([modo + 0x40]) for msg in r.messages)


def _codigos(valor):
    return [{"codigo": cod, "descripcion": desc or "(sin descripción genérica: ver manual del fabricante)"}
            for cod, desc in (valor or [])]


@mcp.tool()
def estado_conexion() -> dict:
    """Conecta con el adaptador y devuelve protocolo, VIN y voltaje de batería."""
    c = _conexion()
    vin = _leer("VIN")
    volt = _leer("ELM_VOLTAGE")
    return {
        "estado": str(c.status()),
        "puerto": c.port_name(),
        "protocolo": c.protocol_name(),
        "vin": vin.decode(errors="ignore") if isinstance(vin, (bytes, bytearray)) else vin,
        "voltaje_bateria": str(volt) if volt is not None else None,
    }


@mcp.tool()
def leer_codigos_falla() -> dict:
    """Lee los códigos de falla guardados (modo 03), los pendientes (modo 07),
    si la luz de 'check engine' está encendida y el estado de los monitores."""
    estado = _leer("STATUS")
    monitores = {}
    if estado is not None:
        for nombre, t in vars(estado).items():
            if isinstance(t, StatusTest) and t.available:
                monitores[nombre] = "completo" if t.complete else "INCOMPLETO"
    guardados = _consultar(obd.commands.GET_DTC)
    pendientes = _consultar(obd.commands.GET_CURRENT_DTC)
    resultado = {
        "luz_check_engine": getattr(estado, "MIL", None),
        "cantidad_codigos": getattr(estado, "DTC_count", None),
        "codigos_guardados": _codigos(guardados.value) if _respondio(guardados, 0x03) else None,
        "codigos_pendientes": _codigos(pendientes.value) if _respondio(pendientes, 0x07) else None,
        "monitores": monitores,
    }
    # Los autos anteriores a CAN no contestan la lista cuando está vacía; el contador sí dice que son 0.
    if (resultado["codigos_guardados"] is None and resultado["cantidad_codigos"] == 0
            and not resultado["luz_check_engine"] and _conexion().protocol_id() in ANTERIORES_A_CAN):
        resultado["codigos_guardados"] = []
        if resultado["codigos_pendientes"] is None:
            resultado["aviso"] = (
                "La computadora no contestó la lista de códigos pendientes. En autos anteriores a CAN es lo habitual "
                "cuando no hay ninguno, pero no lo confirma: si otro escáner mostró un código, pide el número.")
    elif resultado["codigos_guardados"] is None or resultado["codigos_pendientes"] is None:
        resultado["aviso"] = (
            "La computadora no respondió a las listas que aparecen como null: NO significa que no haya códigos. "
            "Revisa la llave en ON y el adaptador, y repite la lectura. Algunos autos anteriores a CAN (aprox. 2008) "
            "no responden cuando no hay códigos: compáralo con cantidad_codigos y luz_check_engine.")
    return resultado


@mcp.tool()
def leer_datos_en_vivo() -> dict:
    """Toma una lectura de los sensores principales (RPM, temperatura, ajustes de combustible,
    sondas O2, MAF, etc.). Solo devuelve los que el auto soporta."""
    datos = {}
    for nombre in SENSORES:
        v = _leer(nombre)
        if v is not None:
            datos[nombre] = str(v)
    return datos


GRABAR_POR_DEFECTO = ["RPM", "SHORT_FUEL_TRIM_1", "LONG_FUEL_TRIM_1", "SHORT_FUEL_TRIM_2",
                      "O2_B1S1", "O2_B1S2", "O2_B2S1", "O2_B2S2", "MAF", "INTAKE_PRESSURE"]
UMBRAL_O2 = 0.45  # voltios: debajo = mezcla pobre, arriba = rica


def _aviso_o2(sensor, por_segundo):
    """Con pocas muestras se pierden cruces y una sonda sana parece lenta."""
    if sensor.startswith("O2_") and por_segundo < 5:
        return ("Menos de 5 muestras por segundo: no alcanza para decir si la sonda está lenta. "
                "Sirve para ver si está trabada. Graba solo esta sonda, o usa un escáner más rápido.")


def _cruces(valores, umbral):
    """Cuántas veces la serie pasa de un lado al otro del umbral."""
    lados = [v > umbral for v in valores]
    return sum(a != b for a, b in zip(lados, lados[1:]))


@mcp.tool()
def grabar_datos(segundos: int = 10, sensores: list[str] | None = None) -> dict:
    """Graba sensores durante varios segundos y devuelve mínimo, máximo y promedio de cada uno.
    Sirve para ver lo que una sola lectura no muestra: si la sonda O2 oscila o está lenta
    (cruces del umbral de 0.45 V), si el ralentí es inestable o si los ajustes de combustible cambian.
    segundos: 1 a 60. sensores: nombres como 'RPM' u 'O2_B1S1'; menos sensores = más muestras por segundo.
    Para evaluar sondas O2, grabar solo las sondas con el motor caliente a ~2500 rpm."""
    segundos = max(1, min(int(segundos), 60))
    nombres = sensores or GRABAR_POR_DEFECTO
    desconocidos = [n for n in nombres if n not in obd.commands]
    if desconocidos:
        return {"error": f"Sensores desconocidos: {desconocidos}", "ejemplos_validos": SENSORES}
    c = _conexion()
    soportados = [n for n in nombres if c.supports(obd.commands[n])]
    series = {n: [] for n in soportados}
    unidades = {}
    inicio = time.monotonic()
    while time.monotonic() - inicio < segundos:
        for n in soportados:
            r = _consultar(obd.commands[n])
            if not r.is_null() and hasattr(r.value, "magnitude"):  # solo valores numéricos
                series[n].append(float(r.value.magnitude))
                unidades[n] = str(r.value.units)
    duracion = time.monotonic() - inicio

    resultado = {}
    for n, vals in series.items():
        if not vals:
            continue
        datos = {"unidad": unidades[n], "muestras": len(vals),
                 "muestras_por_segundo": round(len(vals) / duracion, 1),
                 "minimo": round(min(vals), 3), "maximo": round(max(vals), 3),
                 "promedio": round(sum(vals) / len(vals), 3)}
        if n.startswith("O2_"):
            cruces = _cruces(vals, UMBRAL_O2)
            datos["cruces_0_45V"] = cruces
            datos["cruces_por_10s"] = round(cruces * 10 / duracion, 1)
            if aviso := _aviso_o2(n, len(vals) / duracion):
                datos["aviso"] = aviso
        resultado[n] = datos
    return {"segundos": round(duracion, 1), "sensores": resultado,
            "no_soportados": [n for n in nombres if n not in soportados]}


def _misfire(prueba):
    # el contador viene como cantidad con unidad "count"; lo dejamos como entero
    return int(getattr(prueba.value, "magnitude", prueba.value))


def _modo06_anterior_a_can():
    """Modo 06 antes de CAN: 46, prueba, componente, valor (2 bytes) y límite (2 bytes).
    El bit 7 del componente dice si el límite es mínimo (1) o máximo (0).
    Devuelve también las pruebas que la computadora anuncia pero de las que no dio resultado."""
    def pedir(tid):
        r = _consultar(OBDCommand(f"MODO06_{tid:02X}", "", f"06{tid:02X}".encode(), 0, lambda msgs: msgs, ECU.ALL))
        return [f.data for msg in r.messages for f in msg.frames if f.data[:2] == bytes([0x46, tid]) and len(f.data) >= 7]

    pruebas, sin_resultado = {}, []
    for base in range(0, 0x100, 0x20):
        lista = pedir(base)
        if not lista:
            break
        soportadas = int.from_bytes(lista[0][3:7], "big")
        for tid in (base + i for i in range(1, 32) if soportadas >> (32 - i) & 1):
            resultados = pedir(tid)
            if not resultados:
                sin_resultado.append(f"0x{tid:02X}")
            for d in resultados:
                valor, limite = int.from_bytes(d[3:5], "big"), int.from_bytes(d[5:7], "big")
                es_minimo = bool(d[2] & 0x80)
                pasa = valor >= limite if es_minimo else valor <= limite
                pruebas.setdefault(f"Prueba del fabricante 0x{tid:02X}", []).append({
                    "prueba": f"componente 0x{d[2] & 0x7F:02X}", "valor": str(valor),
                    "minimo": str(limite) if es_minimo else None, "maximo": None if es_minimo else str(limite),
                    "resultado": "pasa" if pasa else "FALLA"})
        if not soportadas & 1:  # el último bit dice si hay otra lista
            break
    return pruebas, sin_resultado


@mcp.tool()
def leer_pruebas_monitores() -> dict:
    """Lee los resultados de las pruebas internas de la computadora (modo 06): fallos de encendido
    por cilindro, catalizador, sondas O2, EVAP, EGR, etc., cada prueba con su valor y sus límites.
    Detecta fallas que todavía no encendieron la luz (por ejemplo, un cilindro que empieza a fallar).
    Cada marca reporta pruebas distintas. En autos anteriores a CAN (aprox. 2008) no hay fallos por cilindro
    y las pruebas salen con número y sin unidad: solo el fabricante define qué miden."""
    c = _conexion()
    if c.protocol_id() in ANTERIORES_A_CAN:
        pruebas, sin_resultado = _modo06_anterior_a_can()
        if not pruebas and not sin_resultado:
            return {"nota": "El auto no reporta pruebas de modo 06."}
        return {"fallos_por_cilindro": {}, "pruebas": pruebas, "sin_resultado": sin_resultado,
                "aviso": "Valores sin unidad, definidos por el fabricante. Un 'pasa' puede ser de un ciclo anterior "
                         "si el monitor de ese sistema está INCOMPLETO. Las de sin_resultado no pasaron ni fallaron: "
                         "lo habitual es que la computadora todavía no las haya corrido."}
    pruebas, por_cilindro = {}, {}
    for cmd in obd.commands[6]:
        if not cmd or cmd.name.startswith("MIDS_") or not c.supports(cmd):
            continue
        r = _consultar(cmd)
        if r.is_null():
            continue
        if cmd.name.startswith("MONITOR_MISFIRE_CYLINDER_"):
            cil = cmd.name.rsplit("_", 1)[1]
            datos = {}
            if not r.value.MISFIRE_AVERAGE.is_null():
                datos["promedio_ultimos_10_ciclos"] = _misfire(r.value.MISFIRE_AVERAGE)
            if not r.value.MISFIRE_COUNT.is_null():
                datos["ciclo_actual"] = _misfire(r.value.MISFIRE_COUNT)
            if datos:
                por_cilindro[cil] = datos
            continue
        resultados = [{"prueba": t.desc or f"Prueba del fabricante 0x{t.tid:02X}",
                       "valor": str(t.value), "minimo": str(t.min), "maximo": str(t.max),
                       "resultado": "pasa" if t.passed else "FALLA"}
                      for t in r.value.tests]
        if resultados:
            pruebas[cmd.desc] = resultados
    if not pruebas and not por_cilindro:
        return {"nota": "El auto no reporta pruebas de modo 06 (común en autos sin CAN o en algunas marcas)."}
    return {"fallos_por_cilindro": por_cilindro, "pruebas": pruebas}


@mcp.tool()
def leer_freeze_frame() -> dict:
    """Lee el 'freeze frame' (modo 02): cómo estaba el motor en el momento exacto
    en que se guardó el código de falla."""
    datos = {}
    anterior = _conexion().protocol_id() in ANTERIORES_A_CAN
    disparador = _consultar(obd.commands.DTC_FREEZE_DTC if anterior else obd.commands.FREEZE_DTC)
    if not _respondio(disparador, 0x02 if anterior else 0x01):
        return {"nota": "El auto no informó si hay freeze frame (no respondió o no lo soporta). "
                        "NO significa que no haya códigos."}
    if not disparador.value or disparador.value[0] == "P0000":  # (codigo, descripcion)
        return {"nota": "No hay freeze frame guardado (no hay códigos confirmados)."}
    datos["codigo_que_lo_disparo"] = disparador.value[0]
    for nombre in SENSORES:
        if "DTC_" + nombre in obd.commands:
            v = _leer("DTC_" + nombre)
            if v is not None:
                datos[nombre] = str(v)
    return datos


@mcp.tool()
def borrar_codigos_falla(confirmar: bool = False) -> dict:
    """Borra los códigos de falla y apaga la luz de 'check engine' (modo 04).
    SOLO usar si el usuario lo pidió explícitamente. Borrar NO repara la falla y reinicia
    los monitores de emisiones (el auto no pasará verificación hasta completar ciclos de manejo).
    Llamar primero sin confirmar para mostrar la advertencia; luego con confirmar=True."""
    if not confirmar:
        return {"borrado": False, "advertencia": (
            "Esto borra los códigos, el freeze frame y reinicia los monitores de emisiones. "
            "No repara nada: si la falla sigue, el código vuelve. Motor apagado y llave en ON. "
            "Pide confirmación al usuario y vuelve a llamar con confirmar=True.")}
    if _respondio(_consultar(obd.commands.CLEAR_DTC), 0x04):
        return {"borrado": True, "nota": "Vuelve a leer los códigos para verificar que se borraron."}
    return {"borrado": None, "nota": (
        "La computadora no confirmó el borrado. Vuelve a leer los códigos para saber si se borraron. "
        "Si siguen ahí, repite con el motor apagado y la llave en ON.")}


if __name__ == "__main__":
    mcp.run()
