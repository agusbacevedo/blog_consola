# Lista títulos, autores y estados sin asumir que los datos estén completos.
def listar_posts(lista):
    if not lista:
        print("No hay posts para mostrar.")
        return

    mostrados = 0
    for indice, post in enumerate(lista, start=1):
        if not isinstance(post, dict):
            print(f"Error: el elemento {indice} no es un post válido.")
            continue

        titulo = post.get("titulo")
        autor = post.get("autor")
        nombre_autor = autor.get("nombre") if isinstance(autor, dict) else None
        estado = post.get("estado")

        if not isinstance(titulo, str) or not titulo.strip():
            titulo = "Sin dato"
        if not isinstance(nombre_autor, str) or not nombre_autor.strip():
            nombre_autor = "Sin dato"
        if not isinstance(estado, str) or not estado.strip():
            estado = "Sin dato"

        print(f"- {titulo} | Autor: {nombre_autor} | Estado: {estado}")
        mostrados += 1

    if mostrados == 0:
        print("No hay posts completos para mostrar.")


# Devuelve los posts cuyo título contiene el término, sin distinguir mayúsculas.
def buscar_por_titulo(lista, termino):
    if not isinstance(termino, str) or not termino.strip():
        print("Error: el término de búsqueda no puede estar vacío.")
        return []

    resultados = []
    for post in lista:
        if not isinstance(post, dict):
            continue
        titulo = post.get("titulo")
        if isinstance(titulo, str) and termino.lower() in titulo.lower():
            resultados.append(post)
    return resultados


# Devuelve los posts que contienen el tag, sin distinguir mayúsculas.
def filtrar_por_tag(lista, tag):
    if not isinstance(tag, str) or not tag.strip():
        print("Error: el tag no puede estar vacío.")
        return []

    resultados = []
    for post in lista:
        if not isinstance(post, dict):
            continue
        tags_post = post.get("tags")
        if not isinstance(tags_post, list):
            continue
        for tag_post in tags_post:
            if isinstance(tag_post, str) and tag_post.lower() == tag.lower():
                resultados.append(post)
                break
    return resultados
