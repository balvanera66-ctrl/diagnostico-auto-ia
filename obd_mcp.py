"""Conector MCP para leer la computadora del auto con un adaptador OBD2 ELM327.

Puerto: variable de entorno OBD_PORT (ej. COM3, o socket://localhost:35000 para el emulador).
Si no se define, python-OBD busca el adaptador solo.
OBD_BAUD (opcional): velocidad fija, ej. 38400, si la autodetección falla.
"""
import os
import time

import obd
from obd.OBDResponse import StatusTest
from obd.protocols.protocol_legacy import LegacyProtocol
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("diagnostico-obd")
_conn = None

_parse_legacy = LegacyProtocol.parse_message


def _parse_con_pendientes(self, message):
    """En autos anteriores a CAN, python-OBD 0.7.3 alinea los códigos guardados (0x43) pero no los
    pendientes (0x47): un P0171 pendiente salía como C3100. Aquí se alinean igual."""
    if any(f.data[0] != 0x47 for f in message.frames):
        return _parse_legacy(self, message)
    message.data = bytearray([0x47, 0x00])  # modo + byte de cantidad, como en CAN
    for f in message.frames:
        message.data += f.data[1:]
    return True


LegacyProtocol.parse_message = _parse_con_pendientes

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


def _conexion():
    global _conn
    if _conn is None or not _conn.is_connected():
        baud = os.environ.get("OBD_BAUD")  # vacío = autodetectar; el emulador (socket://) necesita 38400
        _conn = obd.OBD(os.environ.get("OBD_PORT") or None, baudrate=int(baud) if baud else None, timeout=5)
        if not _conn.is_connected():
            raise RuntimeError(
                f"No se pudo conectar al adaptador (estado: {_conn.status()}). "
                "Revisa: adaptador enchufado al puerto OBD2, llave en ON o motor encendido, "
                "puerto COM correcto en OBD_PORT y que ninguna otra app lo esté usando."
            )
    return _conn


def _consultar(cmd):
    """Consulta al auto. python-OBD no lanza error si el adaptador se desconecta a medio camino:
    devuelve una respuesta vacía, que se confundiría con "sin códigos" o "no soportado".
    Por eso, si la respuesta viene vacía y se perdió la conexión, reconecta una vez y repite."""
    c = _conexion()
    r = c.query(cmd)
    if r.is_null() and not c.is_connected():
        try:
            c = _conexion()
        except RuntimeError as e:
            raise RuntimeError(f"Se perdió la conexión con el adaptador a medio camino. {e}") from e
        r = c.query(cmd)
        if r.is_null() and not c.is_connected():
            raise RuntimeError("Se perdió la conexión con el adaptador otra vez al repetir la lectura. "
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
    if resultado["codigos_guardados"] is None or resultado["codigos_pendientes"] is None:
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
        resultado[n] = datos
    return {"segundos": round(duracion, 1), "sensores": resultado,
            "no_soportados": [n for n in nombres if n not in soportados]}


def _misfire(prueba):
    # el contador viene como cantidad con unidad "count"; lo dejamos como entero
    return int(getattr(prueba.value, "magnitude", prueba.value))


@mcp.tool()
def leer_pruebas_monitores() -> dict:
    """Lee los resultados de las pruebas internas de la computadora (modo 06): fallos de encendido
    por cilindro, catalizador, sondas O2, EVAP, EGR, etc., cada prueba con su valor y sus límites.
    Detecta fallas que todavía no encendieron la luz (por ejemplo, un cilindro que empieza a fallar).
    Solo funciona en autos con protocolo CAN (aprox. 2008 en adelante) y cada marca reporta pruebas distintas."""
    c = _conexion()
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
    disparador = _consultar(obd.commands.FREEZE_DTC)
    if not _respondio(disparador, 0x01):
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
