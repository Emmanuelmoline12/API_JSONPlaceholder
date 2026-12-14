"""Interfaz de usuario para las operaciones sobre albums."""

from negocio.negocio_albums import get_albums, get_album_by_id, post_album, update_album, delete_album
from presentación.entradas import solicitar_entero, solicitar_texto, mostrar_tabla

COLUMNAS = ['Id', 'Id Usuario', 'Título']
ID_MAXIMO = 100


def _fila(a):
    return [a['id'], a['userId'], a['title']]


def _solicitar_id():
    return solicitar_entero('ID (álbum)', ID_MAXIMO)


def _solicitar_datos():
    return {
        'userId': solicitar_entero('ID de usuario', 10),
        'title': solicitar_texto('Título del álbum'),
    }


def obtener_albumes():
    datos = get_albums()
    if datos is not None:
        mostrar_tabla(COLUMNAS, [_fila(a) for a in datos], 35)


def obtener_album_por_id():
    dato = get_album_by_id(_solicitar_id())
    if dato is not None:
        mostrar_tabla(COLUMNAS, [_fila(dato)], 35)


def crear_album():
    post_album(_solicitar_datos())


def actualizar_album():
    id_elegido = _solicitar_id()
    update_album(id_elegido, _solicitar_datos())


def eliminar_album():
    delete_album(_solicitar_id())
