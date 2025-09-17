from actualizar_tarea import cargar_tareas, guardar_tareas
from creartarea import leer_tareas

def eliminar_tarea():
    tareas = cargar_tareas()

    if not tareas:
        print("\nNo hay tareas registradas.")
        return

    intentos = 0
    tarea = None

    while tarea is None:
        tarea_id = input("\nIngresa el ID de la tarea que quieres eliminar: ")
        tarea = next((t for t in tareas if t["id"] == tarea_id), None)

        if not tarea:
            intentos += 1
            print(f"\nNo se encontró una tarea con el ID {tarea_id}. Intenta de nuevo.\n")

            if intentos >= 3:
                print("\nHas intentado 3 veces sin éxito.")
                opcion = input("\n¿Quieres (M)ostrar tareas existentes, (S)alir o (C)ontinuar intentando? ").strip().lower()

                if opcion == "m":
                    leer_tareas()
                    intentos = 0 

                elif opcion == "s":
                    print("\nSaliendo sin eliminar ninguna tarea...")
                    return

                else:  # continuar
                    intentos = 0 

    confirmar = input(f"¿Estás seguro de que quieres eliminar la tarea '{tarea['descripcion']}'? (s/n): ").lower()
    if confirmar != "s":
        print("Eliminación cancelada.")
        return
    
    tareas = [t for t in tareas if t["id"] != tarea_id]

    guardar_tareas(tareas)

    print(f"\nTarea con ID {tarea_id} eliminada correctamente.")