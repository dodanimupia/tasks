import os
from datetime import datetime
from creartarea import leer_tareas

ARCHIVO_TAREAS = "tareas.txt"

def cargar_tareas():
    if not os.path.exists(ARCHIVO_TAREAS):
        return []
    with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
        lineas = f.readlines()
    return [eval(linea.strip()) for linea in lineas]


def guardar_tareas(tareas):
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
        for t in tareas:
            f.write(str(t) + "\n")


def actualizartarea():
    tareas = cargar_tareas()

    if not tareas:
        print("\nNo hay tareas registradas.")
        return
    
    intentos = 0
    tarea = None
    while tarea is None:
        tarea_id = input("\nIngresa el ID de la tarea que quieres modificar: ")
        tarea = next((t for t in tareas if t["id"] == tarea_id), None)

        if not tarea:
            intentos += 1
            print(f"\nNo se encontró una tarea con el ID {tarea_id}. Intenta de nuevo.\n")

            if intentos >= 3:
                print("Has intentado 3 veces sin éxito.")
                opcion = input("\n¿Quieres (M)ostrar tareas existentes, (S)alir o (C)ontinuar intentando? ").strip().lower()

                if opcion == "m":
                    leer_tareas()
                    intentos = 0 
                elif opcion == "s":
                    print("\nSaliendo sin modificar ninguna tarea...")
                    return
                else:
                    intentos = 0 

    print(f"Tarea encontrada: {tarea['descripcion']}")

    campos_validos = ["descripcion", "fecha_limite", "prioridad", "categoria"]

    while True:
        campo = input(f"\n¿Qué campo quieres modificar? ({', '.join(campos_validos)}): ").lower()
        if campo not in campos_validos:
            print("Campo inválido. Intenta nuevamente.")
            continue

        nuevo_valor = input(f"Ingrese el nuevo valor para {campo}: ")

        if campo == "fecha_limite":
            try:
                datetime.strptime(nuevo_valor, "%Y-%m-%d")
            except ValueError:
                print("Formato de fecha inválido. Usa YYYY-MM-DD.")
                continue

        if campo == "prioridad" and nuevo_valor.capitalize() not in ["Alta", "Media", "Baja"]:
            print("Prioridad inválida. Usa: Alta, Media o Baja.")
            continue

        tarea[campo] = nuevo_valor
        guardar_tareas(tareas)

        print(f"Tarea {tarea_id} actualizada con éxito. Nuevo {campo}: {nuevo_valor}")

        seguir = input("¿Desea modificar otro campo de esta tarea? (s/n): ").lower()
        if seguir != "s":
            break

    print(f"Edición finalizada para la tarea {tarea_id}.")
