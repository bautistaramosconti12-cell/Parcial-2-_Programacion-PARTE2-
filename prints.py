def mostrar_menu() -> None:
    """
    Muestra el menu principal del sistema.
    Recibe: Ninguno.
    Devuelve: None.
    """
    print("\n╔══════════════════════════════════════╗")
    print("║   SISTEMA DE EGRESADOS - UTN FRA     ║")
    print("╠══════════════════════════════════════╣")
    print("║  1. Cargar alumnos                   ║")
    print("║  2. Egresados por plan               ║")
    print("║  3. Egresados anteriores al 2000     ║")
    print("║  4. Buscar por nombre o apellido     ║")
    print("║  5. Salon de la fama (promedio >= 9) ║")
    print("║  6. Salir                            ║")
    print("╚══════════════════════════════════════╝")


def mostrar_alumno(alumno: dict) -> None:
    """
    Muestra los datos de un alumno formateados en pantalla.
    Recibe: alumno (dict) -- Diccionario con los datos del alumno.
    Devuelve: None.
    """
    print(f"    Legajo  : {alumno['legajo']}")
    print(f"    Nombre  : {alumno['nombre']} {alumno['apellido']}")
    print(f"    Egreso  : {alumno['egreso']}")
    print(f"    Plan    : {alumno['plan']}")
    print(f"    Promedio: {alumno['nota_promedio']:.2f}")
    print()


def mostrar_egresados_por_plan(lista: list, plan: int) -> None:
    """
    Muestra los alumnos filtrados por plan de estudios.
    Recibe: lista (list), plan (int).
    Devuelve: None.
    """
    print(f"\n-- Egresados con plan {plan} --")
    if len(lista) == 0:
        print("  No hay egresados con ese plan.")
    else:
        for i in range(len(lista)):
            mostrar_alumno(lista[i])


def mostrar_egresados_antes_2000(lista: list, promedio_general: float) -> None:
    """
    Muestra los alumnos egresados antes del anio 2000 y el promedio del grupo.
    Recibe: lista (list), promedio_general (float).
    Devuelve: None.
    """
    print("\n-- Egresados anteriores al anio 2000 --")
    if len(lista) == 0:
        print("  No hay egresados anteriores al anio 2000.")
    else:
        for i in range(len(lista)):
            mostrar_alumno(lista[i])
        print(f"  Promedio general del grupo: {promedio_general:.2f}")


def mostrar_resultado_busqueda(lista: list, termino: str) -> None:
    """
    Muestra los resultados de una busqueda por nombre o apellido.
    Recibe: lista (list), termino (str).
    Devuelve: None.
    """
    print(f"\n-- Resultados para '{termino}' --")
    if len(lista) == 0:
        print("  No se encontraron coincidencias.")
    else:
        for i in range(len(lista)):
            mostrar_alumno(lista[i])


def mostrar_salon_de_la_fama(lista: list) -> None:
    """
    Muestra los alumnos del salon de la fama ordenados por promedio.
    Recibe: lista (list) -- Lista de alumnos destacados.
    Devuelve: None.
    """
    print("\n╔══════════════════════════════════════╗")
    print("║          SALON DE LA FAMA            ║")
    print("╚══════════════════════════════════════╝")
    if len(lista) == 0:
        print("  No hay egresados con promedio >= 9.")
    else:
        for i in range(len(lista)):
            print(f"  #{i + 1} -- {lista[i]['apellido']}, {lista[i]['nombre']} | Promedio: {lista[i]['nota_promedio']:.2f} | Legajo: {lista[i]['legajo']}")


def mostrar_carga_exitosa(cantidad: int) -> None:
    """
    Informa que la carga de datos fue exitosa.
    Recibe: cantidad (int) -- Cantidad de alumnos cargados en total.
    Devuelve: None.
    """
    print(f"\n  [+] Se cargaron {cantidad} alumnos correctamente.")


def mostrar_error_sin_datos() -> None:
    """
    Muestra advertencia si se consultan datos sin haber cargado la lista.
    Recibe: Ninguno.
    Devuelve: None.
    """
    print("\n  [X] Error: No hay datos cargados. Elegi la opcion 1 primero.")


def mostrar_json_guardado() -> None:
    """
    Informa que los datos fueron guardados en el archivo JSON.
    Recibe: Ninguno.
    Devuelve: None.
    """
    print("\n  [+] Datos guardados en 'alumnos.json' correctamente.")


def mostrar_despedida() -> None:
    """
    Muestra el mensaje de cierre del programa.
    Recibe: Ninguno.
    Devuelve: None.
    """
    print("\n  Hasta luego!\n")
