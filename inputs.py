import random

def es_digito(caracter: str) -> bool:
    """
    Verifica si un caracter es un digito numerico.
    Recibe: caracter (str) -- Caracter a evaluar.
    Devuelve: bool -- True si es digito, False si no.
    """
    return caracter >= "0" and caracter <= "9"


def es_letra(caracter: str) -> bool:
    """
    Verifica si un caracter es una letra del alfabeto.
    Recibe: caracter (str) -- Caracter a evaluar.
    Devuelve: bool -- True si es letra, False si no.
    """
    return (caracter >= "a" and caracter <= "z") or (caracter >= "A" and caracter <= "Z")


def es_solo_digitos(cadena: str) -> bool:
    """
    Verifica si toda una cadena esta compuesta unicamente por digitos.
    Recibe: cadena (str) -- Cadena a evaluar.
    Devuelve: bool -- True si todos son digitos, False si no.
    """
    if len(cadena) == 0:
        return False
    for i in range(len(cadena)):
        if not es_digito(cadena[i]):
            return False
    return True


def es_solo_letras_y_espacios(cadena: str) -> bool:
    """
    Verifica si una cadena contiene solo letras y espacios.
    Recibe: cadena (str) -- Cadena a evaluar.
    Devuelve: bool -- True si solo contiene letras y espacios, False si no.
    """
    if len(cadena) == 0:
        return False
    for i in range(len(cadena)):
        if not es_letra(cadena[i]) and cadena[i] != " ":
            return False
    return True


def cadena_a_entero(cadena: str) -> int:
    """
    Convierte una cadena numerica a entero sin usar int().
    Recibe: cadena (str) -- Cadena numerica.
    Devuelve: int -- Valor entero equivalente.
    """
    resultado: int = 0
    for i in range(len(cadena)):
        resultado = resultado * 10 + (ord(cadena[i]) - ord("0"))
    return resultado


def quitar_espacios(cadena: str) -> str:
    """
    Elimina los espacios al inicio y al final de una cadena.
    Recibe: cadena (str) -- Cadena original.
    Devuelve: str -- Cadena sin espacios extremos.
    """
    inicio: int = 0
    fin: int = len(cadena) - 1
    while inicio <= fin and cadena[inicio] == " ":
        inicio += 1
    while fin >= inicio and cadena[fin] == " ":
        fin -= 1
    return cadena[inicio:fin + 1]


def a_minuscula(caracter: str) -> str:
    """
    Convierte un caracter mayuscula a minuscula usando su valor ASCII.
    Recibe: caracter (str) -- Caracter a convertir.
    Devuelve: str -- Caracter en minuscula.
    """
    if caracter >= "A" and caracter <= "Z":
        return chr(ord(caracter) + 32)
    return caracter


def cadena_a_minusculas(cadena: str) -> str:
    """
    Convierte toda una cadena a minusculas sin usar metodos de str.
    Recibe: cadena (str) -- Cadena original.
    Devuelve: str -- Cadena en minusculas.
    """
    resultado: str = ""
    for i in range(len(cadena)):
        resultado = resultado + a_minuscula(cadena[i])
    return resultado


def contiene_subcadena(cadena: str, subcadena: str) -> bool:
    """
    Busca si una subcadena esta contenida dentro de otra cadena.
    Recibe: cadena (str), subcadena (str).
    Devuelve: bool -- True si la subcadena esta contenida, False si no.
    """
    len_c: int = len(cadena)
    len_s: int = len(subcadena)
    if len_s == 0:
        return True
    if len_c < len_s:
        return False
    for i in range(len_c - len_s + 1):
        coincide: bool = True
        for j in range(len_s):
            if cadena[i + j] != subcadena[j]:
                coincide = False
                break
        if coincide:
            return True
    return False


def generar_legajo(legajos_existentes: list) -> int:
    """
    Genera un legajo aleatorio de 6 cifras unico respecto a la lista completa.
    Recibe: legajos_existentes (list) -- Lista de legajos ya registrados.
    Devuelve: int -- Legajo unico de 6 cifras.
    """
    while True:
        num: int = random.randint(100000, 999999)
        repetido: bool = False
        for i in range(len(legajos_existentes)):
            if legajos_existentes[i] == num:
                repetido = True
                break
        if not repetido:
            return num


def opcion_es_valida(opcion: str, minimo: int, maximo: int) -> bool:
    """
    Valida que una opcion sea un numero entero dentro de un rango dado.
    Recibe: opcion (str), minimo (int), maximo (int).
    Devuelve: bool -- True si es valida, False si no.
    """
    if not es_solo_digitos(opcion):
        return False
    valor: int = cadena_a_entero(opcion)
    return valor >= minimo and valor <= maximo


def pedir_opcion_menu() -> str:
    """
    Pide y valida la opcion del menu principal (1 a 6).
    Recibe: Ninguno.
    Devuelve: str -- Opcion valida seleccionada.
    """
    while True:
        opcion: str = quitar_espacios(input("Elegi una opcion: "))
        if opcion_es_valida(opcion, 1, 6):
            return opcion
        print("\n  [X] Opcion invalida. Ingrese un numero entre 1 y 6.")


def pedir_opcion_carga() -> str:
    """
    Pide y valida la opcion de origen de datos (1 o 2).
    Recibe: Ninguno.
    Devuelve: str -- Opcion de carga valida.
    """
    print("\nComo queres cargar los datos?")
    print("  1. Carga manual")
    print("  2. Cargar desde alumnos.json")
    while True:
        opcion: str = quitar_espacios(input("Opcion: "))
        if opcion_es_valida(opcion, 1, 2):
            return opcion
        print("\n  [X] Opcion invalida. Ingrese 1 o 2.")


def pedir_nombre() -> str:
    """
    Pide y valida el nombre del egresado (solo letras, minimo 3 caracteres).
    Recibe: Ninguno.
    Devuelve: str -- Nombre valido ingresado.
    """
    while True:
        nombre: str = quitar_espacios(input("  Nombre: "))
        if not es_solo_letras_y_espacios(nombre):
            print("  [X] El nombre solo puede contener letras y espacios.")
            continue
        if len(nombre) < 3:
            print("  [X] El nombre debe tener al menos 3 caracteres.")
            continue
        return nombre


def pedir_apellido() -> str:
    """
    Pide y valida el apellido del egresado (solo letras, minimo 3 caracteres).
    Recibe: Ninguno.
    Devuelve: str -- Apellido valido ingresado.
    """
    while True:
        apellido: str = quitar_espacios(input("  Apellido: "))
        if not es_solo_letras_y_espacios(apellido):
            print("  [X] El apellido solo puede contener letras y espacios.")
            continue
        if len(apellido) < 3:
            print("  [X] El apellido debe tener al menos 3 caracteres.")
            continue
        return apellido


def pedir_anio_egreso() -> int:
    """
    Pide y valida el anio de egreso entre 1991 y 2026.
    Recibe: Ninguno.
    Devuelve: int -- Anio valido ingresado.
    """
    while True:
        entrada: str = quitar_espacios(input("  Anio de egreso (1991-2026): "))
        if not es_solo_digitos(entrada):
            print("  [X] Ingrese solo numeros.")
            continue
        anio: int = cadena_a_entero(entrada)
        if anio < 1991 or anio > 2026:
            print("  [X] Anio fuera de rango. Ingrese entre 1991 y 2026.")
            continue
        return anio


def pedir_plan() -> int:
    """
    Pide y valida el plan de estudios (1991, 2003 o 2024).
    Recibe: Ninguno.
    Devuelve: int -- Plan valido ingresado.
    """
    planes_validos: list = [1991, 2003, 2024]
    while True:
        entrada: str = quitar_espacios(input("  Plan de estudios (1991, 2003, 2024): "))
        if not es_solo_digitos(entrada):
            print("  [X] Ingrese solo numeros.")
            continue
        plan: int = cadena_a_entero(entrada)
        valido: bool = False
        for i in range(len(planes_validos)):
            if planes_validos[i] == plan:
                valido = True
                break
        if not valido:
            print("  [X] Plan invalido. Elegi entre 1991, 2003 o 2024.")
            continue
        return plan


def pedir_promedio() -> float:
    """
    Pide y valida el promedio del egresado entre 6 y 10.
    Recibe: Ninguno.
    Devuelve: float -- Promedio valido ingresado.
    """
    while True:
        entrada: str = quitar_espacios(input("  Promedio (6-10, usa punto decimal): "))
        tiene_punto: bool = False
        valido: bool = True
        for i in range(len(entrada)):
            if entrada[i] == ".":
                if tiene_punto:
                    valido = False
                    break
                tiene_punto = True
            elif not es_digito(entrada[i]):
                valido = False
                break
        if not valido or len(entrada) == 0:
            print("  [X] Ingresa un numero valido (ej: 7.5).")
            continue
        promedio: float = float(entrada)
        if promedio < 6 or promedio > 10:
            print("  [X] El promedio debe estar entre 6 y 10.")
            continue
        return promedio


def pedir_busqueda() -> str:
    """
    Pide el termino de busqueda por nombre o apellido.
    Recibe: Ninguno.
    Devuelve: str -- Termino ingresado sin espacios extremos.
    """
    busqueda: str = quitar_espacios(input("  Ingresa nombre o apellido a buscar: "))
    return busqueda
