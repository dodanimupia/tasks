import time
from datetime import datetime, timedelta

ahora = datetime.now()
fecha_fin = ahora + timedelta(minutes=10)

while True:
    ahora = datetime.now()
    diferencia = fecha_fin - ahora

    if diferencia.total_seconds() <= 0:
        print("\n¡Tiempo terminado!")
        break

    minutos, segundos = divmod(diferencia.seconds, 60)

    print(f"Cuenta regresiva: {minutos:02d}m {segundos:02d}s", end="\r")
    time.sleep(1)

"""
segundos = 60 
minutos = 180
hora = 3600

while hora > 0:
    print(f"Tiempo restante: {segundos} segundos, {int(minutos/60)} minutos, {(hora/3600):.1f} hora", end="\r")
    time.sleep(1)
    segundos -= 1
    minutos -= 1
    hora -= 1

print("\n¡Tiempo terminado!")"""