# Blog por consola

El programa permite listar, buscar, filtrar y validar posts de un blog desde la consola. No guarda cambios: trabaja con los datos definidos en `blog/datos.py`.

## Ejecución

Desde la carpeta `blog_consola`, ejecutá:

```text
python main.py
```

## Estructura

- `main.py`: importa las funciones y coordina el flujo del programa.
- `blog/__init__.py`: identifica a `blog` como paquete.
- `blog/datos.py`: contiene el perfil del autor, estados, etiquetas y posts.
- `blog/menu.py`: muestra el menú y solicita la opción, el término de búsqueda y el tag.
- `blog/operaciones.py`: lista, busca por título y filtra por tag.
- `blog/validaciones.py`: comprueba la estructura y los campos requeridos de cada post.

## Opciones del menú

1. Ver todos los posts, con título, autor y estado.
2. Buscar por título con coincidencia parcial, sin distinguir mayúsculas.
3. Filtrar por tag, sin distinguir mayúsculas.
4. Validar todos los posts y mostrar el resultado de cada uno.
5. Salir del programa.

El cuarto post no tiene contenido a propósito, para probar la validación.
