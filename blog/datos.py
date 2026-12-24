# Datos principales del perfil y del blog.
perfil_autor = {
    "nombre": "Agustina Acevedo",
    "bio": "Estudiante de Python construyendo su primer blog web.",
    "especialidad": "Python y análisis de datos",
    "redes_sociales": ["https://www.linkedin.com/in/agusbacevedo/"]
}

estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Python", "Django", "Web", "Backend"}

# Hay tres posts completos y uno incompleto para probar la validación.
posts = [
    {
        "id": 1,
        "titulo": "Primeros pasos con Python",
        "contenido": "Una introducción a los conceptos básicos de Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": estados_post[1]
    },
    {
        "id": 2,
        "titulo": "Qué es Django",
        "contenido": "Una mirada inicial al framework Django para la web.",
        "autor": perfil_autor,
        "tags": ["Python", "Django", "Web"],
        "estado": estados_post[0]
    },
    {
        "id": 3,
        "titulo": "Organizando datos con diccionarios",
        "contenido": "Cómo guardar y consultar información con diccionarios.",
        "autor": perfil_autor,
        "tags": ["Python", "Diccionarios"],
        "estado": estados_post[2]
    },
    {
        "id": 4,
        "titulo": "Post incompleto para probar la validación",
        "autor": perfil_autor,
        "tags": ["Backend"],
        "estado": estados_post[0]
    }
]
