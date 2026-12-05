#Jairo Andrés Arteaga Triana    
#1096253443
#Ingeniería electrónica


def calcular_jornada(recurso):
    nombre = recurso[0]
    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def pedir_horas(dia):
    while True:
        try:
            horas = float(input(f"Horas del {dia}: "))

            if horas < 0:
                print("Error: las horas no pueden ser negativas.")
            else:
                return horas

        except ValueError:
            print("Error: ingrese solamente números.")


recursos = []

for i in range(4):
    print(f"\n--- Recurso {i + 1} ---")

    nombre = input("Ingrese el nombre: ")

    lunes = pedir_horas("lunes")
    martes = pedir_horas("martes")
    miercoles = pedir_horas("miércoles")
    jueves = pedir_horas("jueves")
    viernes = pedir_horas("viernes")

    recursos.append([
        nombre,
        lunes,
        martes,
        miercoles,
        jueves,
        viernes
    ])

print("\nRESULTADOS")
print("-" * 40)

for recurso in recursos:
    nombre, total, clasificacion = calcular_jornada(recurso)

    print(f"Nombre: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 40)