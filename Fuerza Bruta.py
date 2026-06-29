import time

def ingresar_proyectos():

    proyectos = []

    cantidad = int(input("Ingrese la cantidad de proyectos: "))

    print()

    for i in range(cantidad):

        print(f"Proyecto {i + 1}")

        nombre = input("Nombre del proyecto: ")

        costo = int(input("Costo del proyecto: "))

        beneficio = int(input("Beneficio esperado: "))

        print()

        proyectos.append({
            "nombre": nombre,
            "costo": costo,
            "beneficio": beneficio
        })

    presupuesto = int(input("Ingrese el presupuesto disponible: "))

    return proyectos, presupuesto


# ----------------------------------------------------------
# MOSTRAR PROYECTOS
# ----------------------------------------------------------

def mostrar_proyectos(proyectos):

    print("\n========== PROYECTOS ==========\n")

    for i, proyecto in enumerate(proyectos):

        print(f"Proyecto {i+1}")

        print("Nombre     :", proyecto["nombre"])
        print("Costo      :", proyecto["costo"])
        print("Beneficio  :", proyecto["beneficio"])

        print("--------------------------------")

# ----------------------------------------------------------
# ALGORITMO FUERZA BRUTA (RECURSIVO)
# ----------------------------------------------------------

def knapsack_fuerza_bruta(proyectos, indice, presupuesto):

    if indice == len(proyectos) or presupuesto == 0:
        return 0, []

    proyecto = proyectos[indice]

    if proyecto["costo"] > presupuesto:
        return knapsack_fuerza_bruta(
            proyectos,
            indice + 1,
            presupuesto
        )

    beneficio1, lista1 = knapsack_fuerza_bruta(
        proyectos,
        indice + 1,
        presupuesto
    )

    beneficio2, lista2 = knapsack_fuerza_bruta(
        proyectos,
        indice + 1,
        presupuesto - proyecto["costo"]
    )

    beneficio2 += proyecto["beneficio"]

    # Elegir la mejor opción
    if beneficio2 > beneficio1:
        return beneficio2, [proyecto] + lista2
    else:
        return beneficio1, lista1


# ----------------------------------------------------------
# MOSTRAR RESULTADOS
# ----------------------------------------------------------

def mostrar_resultado(beneficio, seleccionados, tiempo):

    print("\n========================================")
    print("RESULTADO - FUERZA BRUTA")
    print("========================================")

    print("\nProyectos seleccionados:\n")

    costo_total = 0

    for proyecto in seleccionados:

        print("Proyecto :", proyecto["nombre"])
        print("Costo    :", proyecto["costo"])
        print("Beneficio:", proyecto["beneficio"])
        print()

        costo_total += proyecto["costo"]

    print("----------------------------------------")
    print("Costo total      :", costo_total)
    print("Beneficio máximo :", beneficio)
    print("Tiempo           :", tiempo, "segundos")

# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------

def main():

    proyectos, presupuesto = ingresar_proyectos()

    mostrar_proyectos(proyectos)

    inicio = time.perf_counter()

    beneficio, seleccionados = knapsack_fuerza_bruta(
        proyectos,
        0,
        presupuesto
    )

    fin = time.perf_counter()

    mostrar_resultado(
        beneficio,
        seleccionados,
        fin - inicio
    )


if __name__ == "__main__":
    main()