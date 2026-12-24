from blog.datos import posts
from blog.menu import mostrar_menu, pedir_tag, pedir_termino_busqueda
from blog.operaciones import buscar_por_titulo, filtrar_por_tag, listar_posts
from blog.validaciones import validar_post


if __name__ == "__main__":
    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            listar_posts(posts)
        elif opcion == 2:
            termino = pedir_termino_busqueda()
            resultados = buscar_por_titulo(posts, termino)
            if resultados:
                listar_posts(resultados)
            elif termino.strip():
                print("No se encontraron posts con ese término.")
        elif opcion == 3:
            tag = pedir_tag()
            resultados = filtrar_por_tag(posts, tag)
            if resultados:
                listar_posts(resultados)
            elif tag.strip():
                print("No se encontraron posts con ese tag.")
        elif opcion == 4:
            for indice, post in enumerate(posts, start=1):
                es_valido, mensaje = validar_post(post)
                identificador = post.get("id", indice) if isinstance(post, dict) else indice
                if es_valido:
                    print(f"Post {identificador}: válido - {mensaje}")
                else:
                    print(f"Post {identificador}: inválido - {mensaje}")
        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break
        elif opcion is not None:
            print("Opción inválida, intenta de nuevo.")
