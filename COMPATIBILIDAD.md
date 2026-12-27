# Compatibilidad

Autos y adaptadores probados por la comunidad. Agrega tu prueba (ver [CONTRIBUTING.md](CONTRIBUTING.md)).

✅ funciona · ⚠️ funciona a medias · ❌ no funciona · — no probado

En **Modo 06**, anota si reporta los fallos por cilindro: es lo que más cambia entre marcas.

| Auto (marca, modelo, año, motor) | Adaptador | Conexión | Protocolo | Códigos | Datos en vivo | Freeze frame | Modo 06 | Borrar | Notas |
|---|---|---|---|---|---|---|---|---|---|
| Emulador ELM327-emulator (escenario `car`) | — | TCP | ISO 15765-4 CAN 11/500 | ⚠️ | ✅ | ✅ | ❌ | — | Prueba de referencia; no tenía códigos activos y no soporta modo 06 |
| Chevrolet Tracker 2002, V6 2.5 L | Clon "ELM327 v1.5" | Bluetooth (Windows) | ISO 9141-2 | ⚠️ | ✅ | — | ✅ | — | No tenía códigos: contestó el contador en 0, pero no la lista de pendientes. Modo 06 sin fallos por cilindro (normal antes de CAN). Unas 3 lecturas por segundo. Necesita la versión 0.1.6 o posterior |
