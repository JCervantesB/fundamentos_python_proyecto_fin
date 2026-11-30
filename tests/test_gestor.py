"""Pruebas del gestor de tareas."""

from __future__ import annotations

from datetime import date

from pendientes.gestor import GestorTareas
from pendientes.modelo import Tarea


def test_agregar_asigna_ids_incrementales() -> None:
    gestor = GestorTareas()
    primera = gestor.agregar("Primera")
    segunda = gestor.agregar("Segunda")
    assert primera.id == 1
    assert segunda.id == 2


def test_buscar_completar_y_eliminar() -> None:
    gestor = GestorTareas()
    tarea = gestor.agregar("Revisar contrato")
    assert gestor.buscar_por_id(tarea.id) is tarea

    assert gestor.completo_por_id(tarea.id) is True
    encontrada = gestor.buscar_por_id(tarea.id)
    assert encontrada is not None
    assert encontrada.completada is True

    assert gestor.eliminar_por_id(tarea.id) is True
    assert gestor.buscar_por_id(tarea.id) is None
    assert gestor.completo_por_id(999) is False
    assert gestor.eliminar_por_id(999) is False


def test_filtrar_y_ordenar() -> None:
    gestor = GestorTareas()
    gestor.agregar("Baja", prioridad="baja")
    gestor.agregar("Alta", prioridad="alta")
    gestor.agregar("Media", prioridad="media")
    alta = gestor.buscar_por_id(2)
    assert alta is not None
    alta.completar()

    assert len(gestor.pendientes()) == 2
    assert len(gestor.filtrar_por_estado("completada")) == 1
    assert [t.titulo for t in gestor.ordenar_por_prioridad()] == ["Alta", "Media", "Baja"]


def test_resumen_y_categorias() -> None:
    gestor = GestorTareas()
    gestor.agregar("Una", categoria="casa")
    gestor.agregar("Otra", categoria="trabajo")
    gestor.completo_por_id(1)

    resumen = gestor.resumen()
    assert resumen["total"] == 2
    assert resumen["pendientes"] == 1
    assert resumen["completadas"] == 1
    assert resumen["vencidas"] == 0
    assert gestor.categorias() == {"casa", "trabajo"}


def test_vencidas_considera_la_fecha() -> None:
    gestor = GestorTareas()
    gestor.agregar("Atrasada", vencimiento=date(2026, 1, 1))
    gestor.agregar("Futura", vencimiento=date(2027, 1, 1))
    assert [t.titulo for t in gestor.vencidas(date(2026, 6, 1))] == ["Atrasada"]


def test_la_lista_devuelta_es_una_copia() -> None:
    gestor = GestorTareas([Tarea(id=1, titulo="Original")])
    copia = gestor.tareas
    copia.clear()
    assert len(gestor.tareas) == 1
