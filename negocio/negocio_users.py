"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

from auxiliares.urls import users_url
from negocio.peticiones import obtener, enviar, eliminar


def get_users():
    return obtener(users_url)


def get_user_by_id(user_id):
    return obtener(f'{users_url}/{user_id}')


def post_user(datos):
    enviar('POST', users_url, datos)


def update_user(user_id, datos):
    enviar('PUT', f'{users_url}/{user_id}', datos)


def delete_user(user_id):
    eliminar(f'{users_url}/{user_id}')
