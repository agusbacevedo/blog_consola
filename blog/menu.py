# Muestra el menú y devuelve la opción numérica ingresada.
def mostrar_menu():
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Validar posts")
    print("5. Salir")

    try:
        return int(input("Elige una opción: "))
    except ValueError:
        print("Error: ingresa un número del menú.")
        return None


def pedir_termino_busqueda():
    return input("Ingresa una palabra para buscar en los títulos: ")


def pedir_tag():
    return input("Ingresa el tag que quieres buscar: ")
