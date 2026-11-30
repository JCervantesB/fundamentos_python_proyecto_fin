"""Persistencia de Pendientes: guardar y cargar tareas desde un archivo JSON."""

from __future__ import annotations

import json
from pathlib import Path

from pendientes.modelo import Tarea


class DatosCorruptosError(Exception):
    """Se lanza cuando el archivo de datos no contiene un JSON válido."""


def ruta_por_defecto() -> Path:
    """Devuelve la ruta del archivo de datos junto al paquete."""
    return Path(__file__).resolve().parent.parent.parent / "tareas.json"


def guardar(tareas: list[Tarea], ruta: Path | None = None) -> Path:
    """Guarda la lista de tareas en JSON. Devuelve la ruta usada."""
    destino = ruta if ruta is not None else ruta_por_defecto()
    contenido = [tarea.a_dict() for tarea in tareas]
    with destino.open("w", encoding="utf-8") as archivo:
        json.dump(contenido, archivo, ensure_ascii=False, indent=2)
    return destino


def cargar(ruta: Path | None = None) -> list[Tarea]:
    """Carga las tareas desde JSON. Si no hay archivo, devuelve una lista vacía."""
    origen = ruta if ruta is not None else ruta_por_defecto()
    if not origen.exists():
        return []
    try:
        with origen.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except json.JSONDecodeError as error:
        raise DatosCorruptosError(f"No se pudo leer {origen}: JSON inválido.") from error

    if not isinstance(datos, list):
        raise DatosCorruptosError(f"No se pudo leer {origen}: se esperaba una lista.")

    tareas: list[Tarea] = []
    for elemento in datos:
        if not isinstance(elemento, dict):
            raise DatosCorruptosError(f"No se pudo leer {origen}: elemento no válido.")
        tareas.append(Tarea.desde_dict(elemento))
    return tareas
