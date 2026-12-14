"""Interfaz de usuario para las operaciones sobre todos."""

from negocio.negocio_todos import get_todos, get_todo_by_id, post_todo, update_todo, delete_todo
from presentación.entradas import solicitar_entero, solicitar_texto, solicitar_si_no, mostrar_tabla

COLUMNAS = ['Id', 'Id Usuario', 'Título', 'Completada']
ID_MAXIMO = 200


def _fila(t):
    return [t['id'], t['userId'], t['title'], 'Sí' if t['completed'] else 'No']


def _solicitar_id():
    return solicitar_entero('ID (tarea)', ID_MAXIMO)


def _solicitar_datos():
    return {
        'userId': solicitar_entero('ID de usuario', 10),
        'title': solicitar_texto('Título de la tarea'),
        'completed': solicitar_si_no('¿Está completada?'),
    }


def obtener_tareas():
    datos = get_todos()
    if datos is not None:
        mostrar_tabla(COLUMNAS, [_fila(t) for t in datos], 35)


def obtener_tarea_por_id():
    dato = get_todo_by_id(_solicitar_id())
    if dato is not None:
        mostrar_tabla(COLUMNAS, [_fila(dato)], 35)


def crear_tarea():
    post_todo(_solicitar_datos())


def actualizar_tarea():
    id_elegido = _solicitar_id()
    update_todo(id_elegido, _solicitar_datos())


def eliminar_tarea():
    delete_todo(_solicitar_id())
