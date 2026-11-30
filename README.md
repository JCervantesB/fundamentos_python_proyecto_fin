# Pendientes

Administrador de tareas de consola construido como proyecto transversal del curso **Fundamentos de Python**.

## Requisitos

- Python 3.14 o superior
- [uv](https://docs.astral.sh/uv/), para gestionar el entorno y las dependencias

## Puesta en marcha

```bash
uv sync
uv run python -m pendientes
```

Para instalar el ejecutable del proyecto:

```bash
uv run pendientes
```

## Verificación

```bash
uv run pytest -q
uv run mypy
```

## Estructura

```text
src/pendientes/
├── __init__.py        punto de entrada del paquete
├── __main__.py        permite "python -m pendientes"
├── modelo.py          la clase Tarea y sus tipos
├── gestor.py          operaciones sobre la colección de tareas
├── persistencia.py    guardado y carga en JSON
└── cli.py             menú y entrada del usuario
tests/
├── test_modelo.py
├── test_gestor.py
├── test_persistencia.py
└── test_reto_final.py
```

Las tareas se guardan en `tareas.json`, en la raíz del proyecto. Este archivo se crea al salir de la aplicación y no se versiona.

## Qué demuestra

El proyecto recorre todos los fundamentos del curso: variables y tipos, condicionales y bucles, colecciones, funciones, excepciones, persistencia con JSON, módulos y paquetes, programación orientada a objetos, anotaciones de tipos, análisis estático y fechas.
