"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

from auxiliares.urls import albums_url
from negocio.peticiones import obtener, enviar, eliminar


def get_albums():
    return obtener(albums_url)


def get_album_by_id(album_id):
    return obtener(f'{albums_url}/{album_id}')


def post_album(datos):
    enviar('POST', albums_url, datos)


def update_album(album_id, datos):
    enviar('PUT', f'{albums_url}/{album_id}', datos)


def delete_album(album_id):
    eliminar(f'{albums_url}/{album_id}')
