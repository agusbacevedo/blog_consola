from blog.datos import estados_post


# Valida la estructura y los campos obligatorios de un post.
def validar_post(post):
    if not isinstance(post, dict):
        return False, "el post debe ser un diccionario."

    claves_requeridas = ("id", "titulo", "contenido", "autor", "tags", "estado")
    claves_faltantes = [clave for clave in claves_requeridas if clave not in post]
    if claves_faltantes:
        return False, "faltan las claves: " + ", ".join(claves_faltantes) + "."

    for clave in ("titulo", "contenido"):
        valor = post.get(clave)
        if not isinstance(valor, str) or not valor.strip():
            return False, f"'{clave}' no puede estar vacío."

    autor = post.get("autor")
    if not isinstance(autor, dict):
        return False, "'autor' debe ser un diccionario."
    nombre_autor = autor.get("nombre")
    if not isinstance(nombre_autor, str) or not nombre_autor.strip():
        return False, "'autor' debe incluir un nombre no vacío."

    if not isinstance(post.get("tags"), list):
        return False, "'tags' debe ser una lista."
    if post.get("estado") not in estados_post:
        return False, "'estado' no está incluido en estados_post."

    return True, "post válido."
