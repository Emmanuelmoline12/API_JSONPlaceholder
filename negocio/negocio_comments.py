"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

from auxiliares.urls import comments_url
from negocio.peticiones import obtener, enviar, eliminar


def get_comments():
    return obtener(comments_url)


def get_comment_by_id(comment_id):
    return obtener(f'{comments_url}/{comment_id}')


def post_comment(datos):
    enviar('POST', comments_url, datos)


def update_comment(comment_id, datos):
    enviar('PUT', f'{comments_url}/{comment_id}', datos)


def delete_comment(comment_id):
    eliminar(f'{comments_url}/{comment_id}')
