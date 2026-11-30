"""Modelo de datos de Pendientes: la clase Tarea y sus tipos."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum


class Estado(str, Enum):
    """Estados posibles de una tarea. El valor es el que se guarda en JSON."""

    PENDIENTE = "pendiente"
    EN_CURSO = "en_curso"
    COMPLETADA = "completada"


class Prioridad(str, Enum):
    """Prioridades permitidas. Se usa una tupla para mantener el orden."""

    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


PRIORIDADES: tuple[str, ...] = tuple(p.value for p in Prioridad)
ESTADOS: tuple[str, ...] = tuple(e.value for e in Estado)


class EstadoInvalidoError(ValueError):
    """Se lanza cuando se intenta asignar un estado que no existe."""


class PrioridadInvalidaError(ValueError):
    """Se lanza cuando se intenta asignar una prioridad que no existe."""


@dataclass
class Tarea:
    """Una tarea con identidad, contenido y comportamiento."""

    id: int
    titulo: str
    descripcion: str = ""
    prioridad: str = Prioridad.MEDIA.value
    categoria: str = "general"
    estado: str = Estado.PENDIENTE.value
    vencimiento: date | None = None
    creada_en: date = field(default_factory=date.today)

    def __post_init__(self) -> None:
        if not self.titulo.strip():
            raise ValueError("El título de una tarea no puede estar vacío.")
        if self.prioridad not in PRIORIDADES:
            raise PrioridadInvalidaError(
                f"Prioridad '{self.prioridad}' no válida. Usa una de {', '.join(PRIORIDADES)}."
            )
        if self.estado not in ESTADOS:
            raise EstadoInvalidoError(
                f"Estado '{self.estado}' no válido. Usa una de {', '.join(ESTADOS)}."
            )

    def __str__(self) -> str:
        """Representación legible para mostrar la tarea en la consola."""
        marca = "[x]" if self.estado == Estado.COMPLETADA.value else "[ ]"
        vence = ""
        if self.vencimiento is not None:
            vence = f" · vence {self.vencimiento.isoformat()}"
        return (
            f"{marca} #{self.id} {self.titulo} "
            f"({self.prioridad}, {self.categoria}, {self.estado}{vence})"
        )

    @property
    def completada(self) -> bool:
        """Solo lectura: nadie puede escribir directamente este valor."""
        return self.estado == Estado.COMPLETADA.value

    def completar(self) -> None:
        """Marca la tarea como completada."""
        self.estado = Estado.COMPLETADA.value

    def cambiar_prioridad(self, nueva: str) -> None:
        """Cambia la prioridad, validando el valor antes de asignarlo."""
        if nueva not in PRIORIDADES:
            raise PrioridadInvalidaError(
                f"Prioridad '{nueva}' no válida. Usa una de {', '.join(PRIORIDADES)}."
            )
        self.prioridad = nueva

    def esta_vencida(self, hoy: date | None = None) -> bool:
        """Dice si la tarea está vencida. Sin fecha, se usa la de hoy."""
        if self.vencimiento is None or self.completada:
            return False
        referencia = hoy if hoy is not None else date.today()
        return self.vencimiento < referencia

    def a_dict(self) -> dict[str, object]:
        """Convierte la tarea a un diccionario serializable a JSON."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "prioridad": self.prioridad,
            "categoria": self.categoria,
            "estado": self.estado,
            "vencimiento": (
                self.vencimiento.isoformat() if self.vencimiento is not None else None
            ),
            "creada_en": self.creada_en.isoformat(),
        }

    @classmethod
    def desde_dict(cls, datos: dict[str, object]) -> Tarea:
        """Reconstruye una tarea desde el diccionario que viene de JSON."""
        vencimiento_raw = datos.get("vencimiento")
        vencimiento = (
            date.fromisoformat(str(vencimiento_raw))
            if isinstance(vencimiento_raw, str) and vencimiento_raw
            else None
        )
        creada_raw = datos.get("creada_en")
        creada = (
            date.fromisoformat(str(creada_raw))
            if isinstance(creada_raw, str) and creada_raw
            else date.today()
        )
        return cls(
            id=int(str(datos.get("id", 0))),
            titulo=str(datos.get("titulo", "")),
            descripcion=str(datos.get("descripcion", "")),
            prioridad=str(datos.get("prioridad", Prioridad.MEDIA.value)),
            categoria=str(datos.get("categoria", "general")),
            estado=str(datos.get("estado", Estado.PENDIENTE.value)),
            vencimiento=vencimiento,
            creada_en=creada,
        )
