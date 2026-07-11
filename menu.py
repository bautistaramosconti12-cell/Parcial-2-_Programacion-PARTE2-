from funciones import (carga_manual, filtrar_por_plan, filtrar_antes_2000,
                       calcular_promedio_general, buscar_por_nombre_o_apellido,
                       salon_de_la_fama)
from archivos import leer_json, guardar_json, archivo_existe
from inputs import pedir_opcion_menu, pedir_opcion_carga, pedir_busqueda, pedir_plan
from prints import (mostrar_menu, mostrar_egresados_por_plan, mostrar_egresados_antes_2000,
                    mostrar_resultado_busqueda, mostrar_salon_de_la_fama,
                    mostrar_carga_exitosa, mostrar_error_sin_datos,
                    mostrar_despedida, mostrar_json_guardado)


def menu_carga(lista: list) -> None:
    """
    Maneja las opciones de carga: manual o desde JSON.
    Recibe: lista (list) -- Lista actual de alumnos (se modifica en el lugar).
    Devuelve: None.
    """
    opcion: str = pedir_opcion_carga()

    if opcion == "1":
        carga_manual(lista)
        mostrar_carga_exitosa(len(lista))

    elif opcion == "2":
        if not archivo_existe():
            print("\n  [X] No se encontro el archivo 'alumnos.json' o esta vacio.")
        else:
            datos: list = leer_json()
            for i in range(len(datos)):
                lista.append(datos[i])
            mostrar_carga_exitosa(len(lista))


def ejecutar_menu() -> None:
    """
    Bucle principal del menu del sistema de egresados.
    Recibe: Ninguno.
    Devuelve: None.
    """
    lista: list = []
    datos_cargados: bool = False

    while True:
        mostrar_menu()
        opcion: str = pedir_opcion_menu()

        if opcion == "1":
            menu_carga(lista)
            if len(lista) > 0:
                datos_cargados = True

        elif opcion == "2":
            if not datos_cargados:
                mostrar_error_sin_datos()
            else:
                print("\n-- Filtrar por plan --")
                plan: int = pedir_plan()
                resultado: list = filtrar_por_plan(lista, plan)
                mostrar_egresados_por_plan(resultado, plan)

        elif opcion == "3":
            if not datos_cargados:
                mostrar_error_sin_datos()
            else:
                resultado: list = filtrar_antes_2000(lista)
                promedio_general: float = 0.0
                if len(resultado) > 0:
                    promedio_general = calcular_promedio_general(resultado)
                mostrar_egresados_antes_2000(resultado, promedio_general)

        elif opcion == "4":
            if not datos_cargados:
                mostrar_error_sin_datos()
            else:
                print("\n-- Buscar egresado --")
                termino: str = pedir_busqueda()
                resultado: list = buscar_por_nombre_o_apellido(lista, termino)
                mostrar_resultado_busqueda(resultado, termino)

        elif opcion == "5":
            if not datos_cargados:
                mostrar_error_sin_datos()
            else:
                resultado: list = salon_de_la_fama(lista)
                mostrar_salon_de_la_fama(resultado)

        elif opcion == "6":
            if datos_cargados:
                guardar_json(lista)
                mostrar_json_guardado()
            mostrar_despedida()
            break
