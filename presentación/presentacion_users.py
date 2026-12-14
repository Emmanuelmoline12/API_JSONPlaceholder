"""Interfaz de usuario para las operaciones sobre users."""

from negocio.negocio_users import get_users, get_user_by_id, post_user, update_user, delete_user
from presentación.entradas import solicitar_entero, solicitar_texto, solicitar_email, mostrar_tabla

COLUMNAS = ['Id', 'Nombre', 'Usuario', 'Email', 'Teléfono', 'Sitio web', 'Dirección', 'Empresa']
ID_MAXIMO = 10


def _fila(u):
    return [
        u['id'], u['name'], u['username'], u['email'], u['phone'], u['website'],
        f"{u['address']['street']}, {u['address']['suite']}, {u['address']['city']} "
        f"({u['address']['zipcode']}) geo: {u['address']['geo']['lat']}, {u['address']['geo']['lng']}",
        f"{u['company']['name']}: {u['company']['catchPhrase']} ({u['company']['bs']})",
    ]


def _solicitar_id():
    return solicitar_entero('ID (usuario)', ID_MAXIMO)


def _solicitar_datos():
    return {
        'name': solicitar_texto('Nombre completo'),
        'username': solicitar_texto('Nombre de usuario'),
        'email': solicitar_email('Email'),
        'address': {
            'street': solicitar_texto('Calle'),
            'suite': solicitar_texto('Departamento u oficina'),
            'city': solicitar_texto('Ciudad'),
            'zipcode': solicitar_texto('Código postal'),
            'geo': {
                'lat': solicitar_texto('Latitud'),
                'lng': solicitar_texto('Longitud'),
            },
        },
        'phone': solicitar_texto('Teléfono'),
        'website': solicitar_texto('Sitio web'),
        'company': {
            'name': solicitar_texto('Nombre de la empresa'),
            'catchPhrase': solicitar_texto('Eslogan de la empresa'),
            'bs': solicitar_texto('Giro de la empresa'),
        },
    }


def obtener_usuarios():
    datos = get_users()
    if datos is not None:
        mostrar_tabla(COLUMNAS, [_fila(u) for u in datos], 25)


def obtener_usuario_por_id():
    dato = get_user_by_id(_solicitar_id())
    if dato is not None:
        mostrar_tabla(COLUMNAS, [_fila(dato)], 25)


def crear_usuario():
    post_user(_solicitar_datos())


def actualizar_usuario():
    id_elegido = _solicitar_id()
    update_user(id_elegido, _solicitar_datos())


def eliminar_usuario():
    delete_user(_solicitar_id())
