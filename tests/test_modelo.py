"""Pruebas del modelo Tarea."""

from __future__ import annotations

from datetime import date

import pytest

from pendientes.modelo import EstadoInvalidoError, PrioridadInvalidaError, Tarea


def test_crear_tarea_con_valores_por_defecto() -> None:
    tarea = Tarea(id=1, titulo="Comprar leche")
    assert tarea.estado == "pendiente"
    assert tarea.prioridad == "media"
    assert tarea.categoria == "general"
    assert tarea.vencimiento is None
    assert not tarea.completada


def test_titulo_vacio_se_rechaza() -> None:
    with pytest.raises(ValueError):
        Tarea(id=1, titulo="   ")


def test_estado_invalido_se_rechaza() -> None:
    with pytest.raises(EstadoInvalidoError):
        Tarea(id=1, titulo="Tarea", estado="jefe")


def test_prioridad_invalida_se_rechaza() -> None:
    with pytest.raises(PrioridadInvalidaError):
        Tarea(id=1, titulo="Tarea", prioridad="urgentísima")


def test_completar_cambia_el_estado() -> None:
    tarea = Tarea(id=1, titulo="Tarea")
    tarea.completar()
    assert tarea.completada
    assert tarea.estado == "completada"


def test_cambiar_prioridad_valida() -> None:
    tarea = Tarea(id=1, titulo="Tarea")
    tarea.cambiar_prioridad("alta")
    assert tarea.prioridad == "alta"
    with pytest.raises(PrioridadInvalidaError):
        tarea.cambiar_prioridad("nada")


def test_str_incluye_id_titulo_y_estado() -> None:
    tarea = Tarea(id=7, titulo="Llamar al médico")
    texto = str(tarea)
    assert "#7" in texto
    assert "Llamar al médico" in texto
    assert "pendiente" in texto


def test_vencida_solo_si_hay_fecha_y_no_esta_completada() -> None:
    vencida = Tarea(id=1, titulo="A", vencimiento=date(2026, 1, 1))
    assert vencida.esta_vencida(date(2026, 1, 2))
    assert not vencida.esta_vencida(date(2025, 12, 31))

    vencida.completar()
    assert not vencida.esta_vencida(date(2026, 2, 1))

    sin_fecha = Tarea(id=2, titulo="B")
    assert not sin_fecha.esta_vencida(date(2030, 1, 1))


def test_ida_y_vuelta_a_dict() -> None:
    original = Tarea(
        id=3,
        titulo="Pagar recibo",
        descripcion="Antes del día 10",
        prioridad="alta",
        categoria="hogar",
        vencimiento=date(2026, 12, 10),
        creada_en=date(2026, 11, 1),
    )
    reconstruida = Tarea.desde_dict(original.a_dict())
    assert reconstruida == original
