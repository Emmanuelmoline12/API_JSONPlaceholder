"""Solicitudes HTTP comunes a los recursos de JSONPlaceholder."""

import requests

TIEMPO_ESPERA = 10


def _solicitar(metodo, url, **opciones):
    """Envía la solicitud y devuelve la respuesta si es 2xx; si no, None."""
    try:
        respuesta = requests.request(metodo, url, timeout=TIEMPO_ESPERA, **opciones)
    except requests.RequestException as error:
        print(f'Error de conexión con la API: {error}')
        return None

    if 200 <= respuesta.status_code < 300:
        return respuesta

    print(f'La API respondió con el código {respuesta.status_code}.')
    return None


def obtener(url):
    """GET: devuelve los datos recibidos o None si falla."""
    respuesta = _solicitar('GET', url)
    return respuesta.json() if respuesta is not None else None


def enviar(metodo, url, datos):
    """POST o PUT: envía los datos como JSON y muestra el resultado."""
    respuesta = _solicitar(metodo, url, json=datos)
    if respuesta is None:
        print('No se pudo completar la operación.')
        return

    print('Operación realizada con éxito:')
    print(respuesta.json())


def eliminar(url):
    """DELETE: elimina el objeto indicado por la URL."""
    if _solicitar('DELETE', url) is None:
        print('No se pudo eliminar.')
    else:
        print('Eliminado con éxito.')
