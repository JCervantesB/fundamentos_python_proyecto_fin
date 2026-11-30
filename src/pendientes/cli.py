"""Interfaz de consola de Pendientes."""

from __future__ import annotations

from datetime import date

from pendientes.gestor import GestorTareas
from pendientes.modelo import PRIORIDADES, Tarea
from pendientes.persistencia import DatosCorruptosError, cargar, guardar


def leer_texto(mensaje: str) -> str:
    """Pide texto al usuario y elimina espacios sobrantes."""
    return input(mensaje).strip()


def leer_entero(mensaje: str) -> int | None:
    """Pide un número al usuario. Devuelve None si no es un entero."""
    valor = leer_texto(mensaje)
    try:
        return int(valor)
    except ValueError:
        print("Eso no es un número. Inténtalo de nuevo.")
        return None


def leer_opcion(mensaje: str, permitidas: tuple[str, ...]) -> str:
    """Pide una opción hasta que sea una de las permitidas."""
    while True:
        valor = leer_texto(mensaje).lower()
        if valor in permitidas:
            return valor
        print(f"Opción no válida. Usa una de: {', '.join(permitidas)}.")


def leer_fecha(mensaje: str) -> date | None:
    """Pide una fecha en formato AAAA-MM-DD. Vacío significa ninguna."""
    valor = leer_texto(mensaje)
    if not valor:
        return None
    try:
        return date.fromisoformat(valor)
    except ValueError:
        print("Fecha no válida. Usa el formato AAAA-MM-DD o deja el campo vacío.")
        return None


def mostrar_menu() -> None:
    """Muestra las opciones disponibles."""
    print("\n--- Pendientes ---")
    print("1. Ver todas las tareas")
    print("2. Ver tareas pendientes")
    print("3. Ver tareas vencidas")
    print("4. Agregar una tarea")
    print("5. Completar una tarea")
    print("6. Eliminar una tarea")
    print("7. Ver resumen")
    print("8. Salir")


def mostrar_tareas(tareas: list[Tarea], titulo: str) -> None:
    """Muestra una lista de tareas con un encabezado."""
    print(f"\n{titulo}")
    if not tareas:
        print("  (no hay tareas)")
        return
    for tarea in tareas:
        print(f"  {tarea}")


def agregar_tarea(gestor: GestorTareas) -> None:
    """Pide los datos de una tarea nueva y la agrega al gestor."""
    titulo = leer_texto("Título: ")
    descripcion = leer_texto("Descripción: ")
    prioridad = leer_opcion(f"Prioridad ({', '.join(PRIORIDADES)}): ", PRIORIDADES)
    categoria = leer_texto("Categoría (general): ") or "general"
    vencimiento = leer_fecha("Vencimiento AAAA-MM-DD (opcional): ")
    try:
        tarea = gestor.agregar(
            titulo=titulo,
            descripcion=descripcion,
            prioridad=prioridad,
            categoria=categoria,
            vencimiento=vencimiento,
        )
    except ValueError as error:
        print(f"No se pudo agregar la tarea: {error}")
        return
    print(f"Tarea #{tarea.id} agregada.")


def pedir_id(mensaje: str) -> int | None:
    """Pide un id y comprueba que sea positivo."""
    id_tarea = leer_entero(mensaje)
    if id_tarea is not None and id_tarea <= 0:
        print("El id debe ser un número positivo.")
        return None
    return id_tarea


def procesar_opcion(opcion: str, gestor: GestorTareas) -> bool:
    """Ejecuta una opción del menú. Devuelve False cuando hay que salir."""
    if opcion == "1":
        mostrar_tareas(gestor.ordenar_por_prioridad(), "Todas las tareas")
    elif opcion == "2":
        mostrar_tareas(gestor.pendientes(), "Tareas pendientes")
    elif opcion == "3":
        mostrar_tareas(gestor.vencidas(), "Tareas vencidas")
    elif opcion == "4":
        agregar_tarea(gestor)
    elif opcion == "5":
        id_tarea = pedir_id("Id de la tarea a completar: ")
        if id_tarea is not None:
            print("Tarea completada." if gestor.completo_por_id(id_tarea) else "No existe esa tarea.")
    elif opcion == "6":
        id_tarea = pedir_id("Id de la tarea a eliminar: ")
        if id_tarea is not None:
            print("Tarea eliminada." if gestor.eliminar_por_id(id_tarea) else "No existe esa tarea.")
    elif opcion == "7":
        resumen = gestor.resumen()
        print(
            f"\nResumen: {resumen['total']} tareas · "
            f"{resumen['pendientes']} pendientes · "
            f"{resumen['completadas']} completadas · "
            f"{resumen['vencidas']} vencidas"
        )
    elif opcion == "8":
        return False
    return True


def main() -> None:
    """Punto de entrada de la aplicación."""
    gestor = GestorTareas()
    try:
        gestor = GestorTareas(cargar())
    except DatosCorruptosError as error:
        print(f"Aviso: {error} Se empieza sin tareas.")

    print("Bienvenido a Pendientes.")
    en_curso = True
    while en_curso:
        mostrar_menu()
        opcion = leer_texto("Elige una opción: ")
        if opcion not in {"1", "2", "3", "4", "5", "6", "7", "8"}:
            print("Opción no reconocida. Elige un número del 1 al 8.")
            continue
        en_curso = procesar_opcion(opcion, gestor)

    try:
        guardar(gestor.tareas)
        print("Tareas guardadas. Hasta luego.")
    except OSError as error:
        print(f"No se pudieron guardar las tareas: {error}")
