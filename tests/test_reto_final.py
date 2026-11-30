"""Pruebas del reto final: vencimientos y resumen."""

from __future__ import annotations

from datetime import date

from pendientes.gestor import GestorTareas


def test_filtrar_vencidas_y_pendientes() -> None:
    gestor = GestorTareas()
    gestor.agregar("Vencida", vencimiento=date(2026, 1, 1))
    gestor.agregar("Hoy", vencimiento=date(2026, 6, 1))
    gestor.agregar("Futura", vencimiento=date(2027, 1, 1))
    gestor.completo_por_id(1)

    hoy = date(2026, 6, 1)
    vencidas = gestor.vencidas(hoy)
    assert [t.titulo for t in vencidas] == []

    gestor.agregar("Otra vencida", vencimiento=date(2026, 5, 1))
    assert [t.titulo for t in gestor.vencidas(hoy)] == ["Otra vencida"]


def test_resumen_tras_completar_y_vencer() -> None:
    gestor = GestorTareas()
    gestor.agregar("A", vencimiento=date(2026, 1, 1))
    gestor.agregar("B")
    gestor.completo_por_id(2)

    resumen = gestor.resumen()
    assert resumen["total"] == 2
    assert resumen["pendientes"] == 1
    assert resumen["completadas"] == 1
    assert resumen["vencidas"] == 1
