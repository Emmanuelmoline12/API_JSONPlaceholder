"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

from auxiliares.urls import todos_url
from negocio.peticiones import obtener, enviar, eliminar


def get_todos():
    return obtener(todos_url)


def get_todo_by_id(todo_id):
    return obtener(f'{todos_url}/{todo_id}')


def post_todo(datos):
    enviar('POST', todos_url, datos)


def update_todo(todo_id, datos):
    enviar('PUT', f'{todos_url}/{todo_id}', datos)


def delete_todo(todo_id):
    eliminar(f'{todos_url}/{todo_id}')
