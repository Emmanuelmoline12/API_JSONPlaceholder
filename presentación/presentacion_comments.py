"""Interfaz de usuario para las operaciones sobre comments."""

from negocio.negocio_comments import get_comments, get_comment_by_id, post_comment, update_comment, delete_comment
from presentación.entradas import solicitar_entero, solicitar_texto, solicitar_email, mostrar_tabla

COLUMNAS = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
ID_MAXIMO = 500


def _fila(c):
    return [c['id'], c['postId'], c['name'], c['email'], c['body']]


def _solicitar_id():
    return solicitar_entero('ID (comentario)', ID_MAXIMO)


def _solicitar_datos():
    return {
        'postId': solicitar_entero('ID de la publicación', 100),
        'name': solicitar_texto('Nombre del comentario'),
        'email': solicitar_email('Email'),
        'body': solicitar_texto('Contenido'),
    }


def obtener_comentarios():
    datos = get_comments()
    if datos is not None:
        mostrar_tabla(COLUMNAS, [_fila(c) for c in datos], 35)


def obtener_comentario_por_id():
    dato = get_comment_by_id(_solicitar_id())
    if dato is not None:
        mostrar_tabla(COLUMNAS, [_fila(dato)], 35)


def crear_comentario():
    post_comment(_solicitar_datos())


def actualizar_comentario():
    id_elegido = _solicitar_id()
    update_comment(id_elegido, _solicitar_datos())


def eliminar_comentario():
    delete_comment(_solicitar_id())
