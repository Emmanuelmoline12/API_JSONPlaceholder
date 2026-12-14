"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

from auxiliares.urls import photos_url
from negocio.peticiones import obtener, enviar, eliminar


def get_photos():
    return obtener(photos_url)


def get_photo_by_id(photo_id):
    return obtener(f'{photos_url}/{photo_id}')


def post_photo(datos):
    enviar('POST', photos_url, datos)


def update_photo(photo_id, datos):
    enviar('PUT', f'{photos_url}/{photo_id}', datos)


def delete_photo(photo_id):
    eliminar(f'{photos_url}/{photo_id}')
