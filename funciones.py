from inputs import (pedir_nombre, pedir_apellido, pedir_anio_egreso,
                    pedir_plan, pedir_promedio, generar_legajo,
                    cadena_a_minusculas, contiene_subcadena)


def obtener_legajos(lista: list) -> list:
    """
    Extrae todos los legajos de la lista de alumnos, incluyendo los del JSON.
    Recibe: lista (list) -- Lista completa de alumnos cargados.
    Devuelve: list -- Lista de legajos existentes.
    """
    legajos: list = []
    for i in range(len(lista)):
        legajos.append(lista[i]["legajo"])
    return legajos


def cargar_alumno_manual(lista: list) -> int:
    """
    Pide los datos de un egresado, genera su legajo y lo agrega a la lista.
    Recibe: lista (list) -- Lista actual de alumnos.
    Devuelve: int -- Legajo asignado al nuevo alumno.
    """
    print("\n-- Ingresa los datos del egresado --")
    legajos_existentes: list = obtener_legajos(lista)
    legajo: int = generar_legajo(legajos_existentes)
    nombre: str = pedir_nombre()
    apellido: str = pedir_apellido()
    anio: int = pedir_anio_egreso()
    plan: int = pedir_plan()
    promedio: float = pedir_promedio()

    alumno: dict = {
        "legajo": legajo,
        "nombre": nombre,
        "apellido": apellido,
        "egreso": anio,
        "plan": plan,
        "nota_promedio": promedio
    }
    lista.append(alumno)
    return legajo


def carga_manual(lista: list) -> None:
    """
    Permite cargar multiples alumnos manualmente hasta que el usuario decida parar.
    Recibe: lista (list) -- Lista actual de alumnos (se modifica en el lugar).
    Devuelve: None.
    """
    while True:
        legajo: int = cargar_alumno_manual(lista)
        print(f"\n  [+] Alumno agregado. Legajo asignado: {legajo}")
        continuar: str = input("\n  Queres agregar otro alumno? (s/n): ")
        if continuar != "s" and continuar != "S":
            break


def filtrar_por_plan(lista: list, plan: int) -> list:
    """
    Devuelve los alumnos que pertenecen al plan especificado.
    Recibe: lista (list), plan (int) -- Plan a filtrar.
    Devuelve: list -- Lista de alumnos del plan indicado.
    """
    resultado: list = []
    for i in range(len(lista)):
        if lista[i]["plan"] == plan:
            resultado.append(lista[i])
    return resultado


def calcular_promedio_general(lista: list) -> float:
    """
    Calcula el promedio general de nota_promedio de una lista de alumnos.
    Recibe: lista (list) -- Lista de alumnos.
    Devuelve: float -- Promedio general del grupo.
    """
    suma: float = 0
    for i in range(len(lista)):
        suma += lista[i]["nota_promedio"]
    return suma / len(lista)


def filtrar_antes_2000(lista: list) -> list:
    """
    Devuelve los alumnos egresados antes del anio 2000.
    Recibe: lista (list) -- Lista completa de alumnos.
    Devuelve: list -- Lista de alumnos egresados antes del 2000.
    """
    resultado: list = []
    for i in range(len(lista)):
        if lista[i]["egreso"] < 2000:
            resultado.append(lista[i])
    return resultado


def buscar_por_nombre_o_apellido(lista: list, termino: str) -> list:
    """
    Busqueda parcial e insensible a mayusculas en nombre o apellido.
    Recibe: lista (list), termino (str) -- Termino a buscar.
    Devuelve: list -- Lista de alumnos que coinciden con el termino.
    """
    termino_lower: str = cadena_a_minusculas(termino)
    resultado: list = []
    for i in range(len(lista)):
        nombre_lower: str = cadena_a_minusculas(lista[i]["nombre"])
        apellido_lower: str = cadena_a_minusculas(lista[i]["apellido"])
        if contiene_subcadena(nombre_lower, termino_lower) or contiene_subcadena(apellido_lower, termino_lower):
            resultado.append(lista[i])
    return resultado


def salon_de_la_fama(lista: list) -> list:
    """
    Devuelve alumnos con nota_promedio >= 9, ordenados de mayor a menor.
    Usa ordenamiento por seleccion (selection sort) descendente.
    Recibe: lista (list) -- Lista completa de alumnos.
    Devuelve: list -- Lista ordenada de alumnos destacados.
    """
    candidatos: list = []
    for i in range(len(lista)):
        if lista[i]["nota_promedio"] >= 9:
            candidatos.append(lista[i])

    for i in range(len(candidatos)):
        pos_max: int = i
        for j in range(i + 1, len(candidatos)):
            if candidatos[j]["nota_promedio"] > candidatos[pos_max]["nota_promedio"]:
                pos_max = j
        aux: dict = candidatos[i]
        candidatos[i] = candidatos[pos_max]
        candidatos[pos_max] = aux

    return candidatos
