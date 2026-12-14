"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comentarios,
    obtener_comentario_por_id,
    crear_comentario,
    actualizar_comentario,
    eliminar_comentario
)
from presentación.presentacion_albums import (
    obtener_albumes,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentación.presentacion_photos import (
    obtener_fotos,
    obtener_foto_por_id,
    crear_foto,
    actualizar_foto,
    eliminar_foto
)
from presentación.presentacion_todos import (
    obtener_tareas,
    obtener_tarea_por_id,
    crear_tarea,
    actualizar_tarea,
    eliminar_tarea
)
from presentación.presentacion_users import (
    obtener_usuarios,
    obtener_usuario_por_id,
    crear_usuario,
    actualizar_usuario,
    eliminar_usuario
)

METODOS = ("GET (todos)", "GET por ID", "POST", "PUT", "DELETE")

# Funciones de cada grupo, en el mismo orden que METODOS.
OPERACIONES = {
    "posts": (
        obtener_posts,
        obtener_post_por_id,
        crear_post,
        actualizar_post,
        eliminar_post,
    ),
    "comments": (
        obtener_comentarios,
        obtener_comentario_por_id,
        crear_comentario,
        actualizar_comentario,
        eliminar_comentario,
    ),
    "albums": (
        obtener_albumes,
        obtener_album_por_id,
        crear_album,
        actualizar_album,
        eliminar_album,
    ),
    "photos": (
        obtener_fotos,
        obtener_foto_por_id,
        crear_foto,
        actualizar_foto,
        eliminar_foto,
    ),
    "todos": (
        obtener_tareas,
        obtener_tarea_por_id,
        crear_tarea,
        actualizar_tarea,
        eliminar_tarea,
    ),
    "users": (
        obtener_usuarios,
        obtener_usuario_por_id,
        crear_usuario,
        actualizar_usuario,
        eliminar_usuario,
    ),
}


def menu_grupo(grupo):
    """Solicita y ejecuta una operación GET o CRUD para el grupo indicado."""
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for numero, metodo in enumerate(METODOS, start=1):
            print(f"{numero}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in ("1", "2", "3", "4", "5"):
            OPERACIONES[grupo][int(seleccion) - 1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_principal():
    """Muestra los grupos de datos hasta que el usuario decida salir."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("0. Salir")

        seleccion = input("Seleccione el grupo de datos [0-6]: ").strip()
        if seleccion == "0":
            return
        if seleccion in grupos:
            menu_grupo(grupos[seleccion])
        else:
            print("Opción no válida. Intente nuevamente.")
