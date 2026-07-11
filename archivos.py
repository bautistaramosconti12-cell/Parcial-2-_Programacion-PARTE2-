import json

NOMBRE_ARCHIVO: str = "alumnos.json"


def leer_json() -> list:
    """
    Lee el archivo alumnos.json y devuelve la lista de alumnos.
    Recibe: Ninguno.
    Devuelve: list -- Lista de alumnos o lista vacia si el archivo no tiene datos.
    """
    archivo = open(NOMBRE_ARCHIVO, "r", encoding="utf-8")
    contenido: str = archivo.read()
    archivo.close()

    if len(contenido) == 0:
        return []

    lista: list = json.loads(contenido)
    return lista


def guardar_json(lista: list) -> None:
    """
    Guarda la lista de alumnos en alumnos.json con formato legible.
    Recibe: lista (list) -- Lista de alumnos a guardar.
    Devuelve: None.
    """
    archivo = open(NOMBRE_ARCHIVO, "w", encoding="utf-8")
    archivo.write(json.dumps(lista, indent=4, ensure_ascii=False))
    archivo.close()


def archivo_existe() -> bool:
    """
    Verifica si el archivo alumnos.json existe abriendo en modo append+lectura.
    No usa try/except: si el archivo no existe, open con 'a+' lo crea vacio.
    Recibe: Ninguno.
    Devuelve: bool -- True si el archivo existia con contenido, False si no.
    """
    archivo = open(NOMBRE_ARCHIVO, "a+")
    archivo.seek(0)
    contenido: str = archivo.read()
    archivo.close()
    return len(contenido) > 0
