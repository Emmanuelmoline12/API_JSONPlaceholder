# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** los seis grupos (`posts`, `comments`, `albums`, `photos`, `todos` y `users`) tienen GET, GET por ID, POST, PUT y DELETE.

---

## Ejecutar la aplicación

Se requiere Python y las dependencias `requests` y `prettytable`. Si no están instaladas en el intérprete seleccionado, instalar con:

```bash
python -m pip install -r requirements.txt
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite seleccionar uno de estos grupos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

Cada grupo abre su propio submenú. Con `0` se sale del programa.

<div style="page-break-after: always;"></div>

---

## Ejemplo implementado: `posts`

Al seleccionar `posts`, se muestran las operaciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todas las publicaciones. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra esa publicación. |
| 3 | POST | Solicita los datos y crea una publicación de prueba. |
| 4 | PUT | Solicita los datos y actualiza una publicación de prueba. El ID ingresado debe estar entre 1 y 100. |
| 5 | DELETE | Solicita el ID y elimina una publicación de prueba. |
| 6 | — | Sale del submenú. |

El código de referencia está organizado así:

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `presentación/menu_api.py` | Muestra el menú principal y el submenú de `posts`. |
| `presentación/presentacion_posts.py` | Solicita datos al usuario y presenta los resultados. |
| `negocio/negocio_posts.py` | Envía las solicitudes HTTP y procesa sus respuestas. |
| `main.py` | Inicia la aplicación. |

### Datos de una publicación

El recurso `posts` usa estos campos:

```json
{
  "userId": 1,
  "title": "Título de la publicación",
  "body": "Contenido de la publicación"
}
```

Al crear una publicación, JSONPlaceholder devuelve además un `id` de ejemplo. Para obtener una publicación por ID, actualizarla o eliminarla se usa la ruta `/posts/{id}`.

### Respuestas HTTP

Una respuesta se considera exitosa si su código pertenece al rango 2xx:

```python
200 <= respuesta.status_code < 300
```

Por ejemplo, GET y PUT suelen responder `200`, mientras que POST suele responder `201`. JSONPlaceholder es una API de demostración: POST, PUT y DELETE devuelven respuestas de ejemplo, pero los cambios no quedan guardados permanentemente.

<div style="page-break-after: always;"></div>

---

## Recursos implementados

Cada grupo tiene su módulo en `negocio/` y en `presentación/`. Las solicitudes HTTP comunes están en `negocio/peticiones.py` y las validaciones de entrada en `presentación/entradas.py`.

| Grupo | Campos | IDs válidos |
| --- | --- | --- |
| `comments` | `postId`, `name`, `email`, `body` | 1 a 500 |
| `albums` | `userId`, `title` | 1 a 100 |
| `photos` | `albumId`, `title`, `url`, `thumbnailUrl` | 1 a 5000 |
| `todos` | `userId`, `title`, `completed` | 1 a 200 |
| `users` | `name`, `username`, `email`, `address`, `phone`, `website`, `company` | 1 a 10 |
