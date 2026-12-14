"""Interfaz de usuario para las operaciones sobre photos."""

from negocio.negocio_photos import get_photos, get_photo_by_id, post_photo, update_photo, delete_photo
from presentación.entradas import solicitar_entero, solicitar_texto, solicitar_url, mostrar_tabla

COLUMNAS = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
ID_MAXIMO = 5000


def _fila(f):
    return [f['id'], f['albumId'], f['title'], f['url'], f['thumbnailUrl']]


def _solicitar_id():
    return solicitar_entero('ID (foto)', ID_MAXIMO)


def _solicitar_datos():
    return {
        'albumId': solicitar_entero('ID del álbum', 100),
        'title': solicitar_texto('Título de la foto'),
        'url': solicitar_url('URL de la foto'),
        'thumbnailUrl': solicitar_url('URL de la miniatura'),
    }


def obtener_fotos():
    datos = get_photos()
    if datos is not None:
        mostrar_tabla(COLUMNAS, [_fila(f) for f in datos], 35)


def obtener_foto_por_id():
    dato = get_photo_by_id(_solicitar_id())
    if dato is not None:
        mostrar_tabla(COLUMNAS, [_fila(dato)], 35)


def crear_foto():
    post_photo(_solicitar_datos())


def actualizar_foto():
    id_elegido = _solicitar_id()
    update_photo(id_elegido, _solicitar_datos())


def eliminar_foto():
    delete_photo(_solicitar_id())
