"""Conector MCP para leer la computadora del auto con un adaptador OBD2 ELM327.

Puerto: variable de entorno OBD_PORT (ej. COM3, o socket://localhost:35000 para el emulador).
Si no se define, python-OBD busca el adaptador solo.
OBD_BAUD (opcional): velocidad fija, ej. 38400, si la autodetección falla.
"""
import os

import obd
from obd.OBDResponse import StatusTest
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("diagnostico-obd")
_conn = None

# Sensores que más sirven para diagnosticar; solo se leen los que el auto soporta.
SENSORES = [
    "RPM", "SPEED", "COOLANT_TEMP", "INTAKE_TEMP", "ENGINE_LOAD", "THROTTLE_POS",
    "MAF", "INTAKE_PRESSURE", "TIMING_ADVANCE",
    "SHORT_FUEL_TRIM_1", "LONG_FUEL_TRIM_1", "SHORT_FUEL_TRIM_2", "LONG_FUEL_TRIM_2",
    "O2_B1S1", "O2_B1S2", "O2_B2S1", "O2_B2S2",
    "FUEL_STATUS", "FUEL_LEVEL", "FUEL_PRESSURE", "CONTROL_MODULE_VOLTAGE",
    "RUN_TIME", "DISTANCE_W_MIL", "DISTANCE_SINCE_DTC_CLEAR", "CATALYST_TEMP_B1S1",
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


def _leer(nombre):
    cmd = obd.commands[nombre]
    c = _conexion()
    if not c.supports(cmd):
        return None
    r = c.query(cmd)
    return None if r.is_null() else r.value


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
    return {
        "luz_check_engine": getattr(estado, "MIL", None),
        "cantidad_codigos": getattr(estado, "DTC_count", None),
        "codigos_guardados": _codigos(_leer("GET_DTC")),
        "codigos_pendientes": _codigos(_leer("GET_CURRENT_DTC")),
        "monitores": monitores,
    }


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


@mcp.tool()
def leer_freeze_frame() -> dict:
    """Lee el 'freeze frame' (modo 02): cómo estaba el motor en el momento exacto
    en que se guardó el código de falla."""
    datos = {}
    disparador = _leer("FREEZE_DTC")
    if not disparador or disparador[0] == "P0000":  # (codigo, descripcion)
        return {"nota": "No hay freeze frame guardado (no hay códigos confirmados)."}
    datos["codigo_que_lo_disparo"] = disparador[0]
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
    r = _conexion().query(obd.commands.CLEAR_DTC)
    return {"borrado": not r.is_null(),
            "nota": "Vuelve a leer los códigos para verificar que se borraron."}


if __name__ == "__main__":
    mcp.run()
