import os
import random
from datetime import datetime

ARCHIVO_TAREAS = "tareas.txt"

def generar_id_unico():
    existentes = set()

    if os.path.exists(ARCHIVO_TAREAS):
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
            lineas = f.readlines()
            for linea in lineas:
                tarea = eval(linea.strip())
                existentes.add(tarea["id"])

    while True:
        nuevo_id = str(random.randint(100000, 999999))
        if nuevo_id not in existentes:
            return nuevo_id

def crear_tarea():
    descripcion = input("Descripción de la tarea: ")
    fecha_limite = input("Fecha límite (YYYY-MM-DD): ")
    prioridad = input("Prioridad (Alta, Media, Baja): ")
    categoria = input("Categorías (Trabajo, Personal, Otro): ")

    tarea_id = generar_id_unico()

    tarea = {
        "id": tarea_id,
        "descripcion": descripcion,
        "fecha_limite": fecha_limite,
        "prioridad": prioridad,
        "categoria": categoria,
    }

    with open(ARCHIVO_TAREAS, "a", encoding="utf-8") as f:
        f.write(str(tarea) + "\n")

    print(f"\nTarea creada con éxito. ID: {tarea_id}")

def leer_tareas(filtro=None, ordenar_por=None):
    if not os.path.exists(ARCHIVO_TAREAS):
        print("No hay tareas registradas.")
        return

    with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    tareas = [eval(linea.strip()) for linea in lineas]

    if filtro:
        clave, valor = filtro
        tareas = [t for t in tareas if t[clave].lower() == valor.lower()]

    if ordenar_por:
        if ordenar_por == "fecha_limite":
            tareas.sort(key=lambda x: datetime.strptime(x["fecha_limite"], "%Y-%m-%d"))
        else:
            tareas.sort(key=lambda x: x[ordenar_por].lower())

    for t in tareas:
        print(f"""
---------------------------------------------

ID: {t['id']}
Descripción: {t['descripcion']}
Fecha límite: {t['fecha_limite']}
Prioridad: {t['prioridad']}
Categoría: {t['categoria']}

---------------------------------------------
    """)

