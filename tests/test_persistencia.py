"""Pruebas de persistencia: guardar, cargar y casos de archivo ausente o corrupto."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pytest

from pendientes.modelo import Tarea
from pendientes.persistencia import DatosCorruptosError, cargar, guardar


def test_guardar_y_cargar_en_ruta_temporal(tmp_path: Path) -> None:
    ruta = tmp_path / "tareas.json"
    originales = [
        Tarea(id=1, titulo="Primera", vencimiento=date(2026, 12, 1)),
        Tarea(id=2, titulo="Segunda", estado="completada"),
    ]
    guardar(originales, ruta)
    cargadas = cargar(ruta)
    assert cargadas == originales


def test_archivo_inexistente_devuelve_lista_vacia(tmp_path: Path) -> None:
    assert cargar(tmp_path / "no_existe.json") == []


def test_json_invalido_lanza_datos_corruptos(tmp_path: Path) -> None:
    ruta = tmp_path / "roto.json"
    ruta.write_text("{ esto no es json", encoding="utf-8")
    with pytest.raises(DatosCorruptosError):
        cargar(ruta)


def test_json_con_estructura_rara_lanza_datos_corruptos(tmp_path: Path) -> None:
    ruta = tmp_path / "raro.json"
    ruta.write_text(json.dumps({"tareas": []}), encoding="utf-8")
    with pytest.raises(DatosCorruptosError):
        cargar(ruta)


def test_se_guarda_con_utf8_y_sin_escapar_acentos(tmp_path: Path) -> None:
    ruta = tmp_path / "tareas.json"
    guardar([Tarea(id=1, titulo="Comprar leche")], ruta)
    contenido = ruta.read_text(encoding="utf-8")
    assert "Comprar leche" in contenido
