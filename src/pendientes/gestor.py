"""Operaciones de Pendientes: crear, listar, filtrar, completar y eliminar tareas."""

from __future__ import annotations

from datetime import date

from pendientes.modelo import (
    PRIORIDADES,
    Tarea,
)


class GestorTareas:
    """Administra una colección de tareas en memoria."""

    def __init__(self, tareas: list[Tarea] | None = None) -> None:
        self._tareas: list[Tarea] = list(tareas) if tareas is not None else []

    @property
    def tareas(self) -> list[Tarea]:
        """Devuelve una copia, para que nadie modifique la lista desde fuera."""
        return list(self._tareas)

    def _siguiente_id(self) -> int:
        if not self._tareas:
            return 1
        return max(tarea.id for tarea in self._tareas) + 1

    def agregar(
        self,
        titulo: str,
        descripcion: str = "",
        prioridad: str = "media",
        categoria: str = "general",
        vencimiento: date | None = None,
    ) -> Tarea:
        """Crea una tarea nueva, la guarda y la devuelve."""
        tarea = Tarea(
            id=self._siguiente_id(),
            titulo=titulo,
            descripcion=descripcion,
            prioridad=prioridad,
            categoria=categoria,
            vencimiento=vencimiento,
        )
        self._tareas.append(tarea)
        return tarea

    def buscar_por_id(self, id_tarea: int) -> Tarea | None:
        """Devuelve la tarea con ese id, o None si no existe."""
        return next((t for t in self._tareas if t.id == id_tarea), None)

    def completo_por_id(self, id_tarea: int) -> bool:
        """Marca una tarea como completada. Devuelve False si no existe."""
        tarea = self.buscar_por_id(id_tarea)
        if tarea is None:
            return False
        tarea.completar()
        return True

    def eliminar_por_id(self, id_tarea: int) -> bool:
        """Elimina una tarea. Devuelve False si no existe."""
        tarea = self.buscar_por_id(id_tarea)
        if tarea is None:
            return False
        self._tareas.remove(tarea)
        return True

    def filtrar_por_estado(self, estado: str) -> list[Tarea]:
        """Devuelve las tareas que tienen ese estado."""
        return [t for t in self._tareas if t.estado == estado]

    def pendientes(self) -> list[Tarea]:
        """Atajo con el nombre que usa el menú."""
        return self.filtrar_por_estado("pendiente")

    def vencidas(self, hoy: date | None = None) -> list[Tarea]:
        """Devuelve las tareas vencidas y no completadas."""
        return [t for t in self._tareas if t.esta_vencida(hoy)]

    def ordenar_por_prioridad(self) -> list[Tarea]:
        """Devuelve las tareas ordenadas por prioridad, de alta a baja."""
        orden = {nombre: indice for indice, nombre in enumerate(reversed(PRIORIDADES))}
        return sorted(self._tareas, key=lambda t: orden.get(t.prioridad, 99))

    def resumen(self) -> dict[str, int]:
        """Cuenta tareas por estado, para mostrar un resumen."""
        return {
            "total": len(self._tareas),
            "pendientes": len(self.pendientes()),
            "completadas": len(self.filtrar_por_estado("completada")),
            "vencidas": len(self.vencidas()),
        }

    def categorias(self) -> set[str]:
        """Devuelve las categorías distintas que se están usando."""
        return {t.categoria for t in self._tareas}
