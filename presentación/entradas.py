"""Validación de entradas y tablas comunes a la presentación."""

from prettytable import PrettyTable, HRuleStyle


def solicitar_entero(mensaje, maximo):
    """Solicita un entero entre 1 y el máximo indicado."""
    while True:
        try:
            numero = int(input(f'{mensaje} [1-{maximo}]: '))
        except ValueError:
            print('Ingrese un número entero válido.')
            continue
        if 1 <= numero <= maximo:
            return numero
        print(f'El número debe estar entre 1 y {maximo}.')


def solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(f'{mensaje}: ').strip()
        if texto:
            return texto
        print('Este campo no puede quedar vacío.')


def solicitar_email(mensaje):
    """Solicita un correo con formato usuario@dominio.ext."""
    while True:
        email = solicitar_texto(mensaje)
        usuario, _, dominio = email.partition('@')
        if usuario and '.' in dominio.strip('.') and ' ' not in email and '@' not in dominio:
            return email
        print('Ingrese un correo válido.')


def solicitar_url(mensaje):
    """Solicita una URL que comience con http:// o https://."""
    while True:
        url = solicitar_texto(mensaje)
        if url.startswith(('http://', 'https://')):
            return url
        print('La URL debe comenzar con http:// o https://')


def solicitar_si_no(mensaje):
    """Solicita s o n y devuelve un booleano."""
    while True:
        respuesta = input(f'{mensaje} [s/n]: ').strip().lower()
        if respuesta in ('s', 'n'):
            return respuesta == 's'
        print('Responda s o n.')


def mostrar_tabla(columnas, filas, ancho=30):
    """Muestra las filas en una tabla con las columnas indicadas."""
    if not filas:
        print('No hay datos para mostrar.')
        return
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = columnas
    tabla.max_width = ancho
    tabla.add_rows(filas)
    print(tabla)
