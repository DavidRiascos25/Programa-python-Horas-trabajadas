# Datos de ejemplo: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_ejemplo = [
    ["Ana Torres",   9,   9, 8, 10,  8],   # 44 horas
    ["Carlos Ruiz",  7,   8, 6,  8,  7],   # 36 horas
    ["Laura Gómez",  8,   8, 8,  8,  8],   # 40 horas
    ["Miguel Pérez", 8.5, 9, 8, 9.5, 8],   # 43 horas
]

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def pedir_horas(dia):
    # Repite la pregunta hasta que el usuario escriba un número válido
    while True:
        texto = input(f"  Horas del {dia}: ")
        try:
            horas = float(texto)
        except ValueError:
            print("  Eso no es un número, intenta de nuevo.")
            continue

        if horas < 0:
            print("  Las horas no pueden ser negativas, intenta de nuevo.")
            continue

        return horas


def pedir_datos():
    # Arma la matriz con los datos que escribe el usuario
    matriz = []
    for i in range(1, 5):
        print(f"Recurso {i}")
        nombre = input("  Nombre: ")
        fila = [nombre]
        for dia in dias:
            fila.append(pedir_horas(dia))
        matriz.append(fila)
    return matriz


def calcular_jornada(fila):
    # El nombre es el primer dato, las horas van del segundo en adelante
    nombre = fila[0]
    total = sum(fila[1:])

    # Más de 40 horas es sobretiempo, 40 o menos es horario estándar
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total, clasificacion


def main():
    print("¿Qué datos quieres usar?")
    print("1. Datos de ejemplo")
    print("2. Ingresar datos manualmente")
    opcion = input("Elige 1 o 2: ")

    if opcion == "2":
        horas_equipo = pedir_datos()
    else:
        horas_equipo = horas_ejemplo

    print()
    print("Reporte semanal de horas")
    print()

    for fila in horas_equipo:
        nombre, total, clasificacion = calcular_jornada(fila)
        print(f"{nombre} | Total: {total} horas | {clasificacion}")


main()