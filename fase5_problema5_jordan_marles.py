# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022) - Grupo: 213022_643
# Fase 5 - Evaluación Final POA | Problema #5: Horas trabajadas del equipo
# Estudiante: Jordan Vladimir Marles Bonilla
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# ==============================================================================

# 1. Constantes
# Límite de horas que puede tener un solo día y tope semanal antes de ser sobretiempo
HORAS_MAX_DIA = 24
HORARIO_ESTANDAR_SEMANAL = 40

# 2. Funciones

def validar_tipo_dato(matriz):
    # Reviso fila por fila que los datos vengan con el formato correcto
    for fila in matriz:
        nombre = fila[0]
        # El primer dato debe ser texto y no puede venir vacío ni con puros espacios
        if not isinstance(nombre, str) or nombre.strip() == "":
            print("Error: El nombre debe ser texto o no estar vacio")
            return False
        # Recorro desde la posición 1 en adelante para revisar solo las horas
        for horas_dia in fila[1:]:
            # Verifico que cada hora sea número (descartando booleanos) y esté entre 0 y 24
            if isinstance(horas_dia, bool) or not isinstance(horas_dia, (int, float)) or horas_dia < 0 or horas_dia > HORAS_MAX_DIA:
                print(f"Error: las horas deben ser números entre 0 y {HORAS_MAX_DIA}")
                return False
    # Si todas las filas pasaron las pruebas, apruebo la matriz completa
    return True
    
def clasificacion_horaria(horas_semana):
    # Inicio el acumulador en cero para ir sumando las horas de la semana
    horas_semanales = 0
    for horas_dia in horas_semana:
        horas_semanales += horas_dia
    # Si supera las 40 horas es sobretiempo; si llega hasta 40 exactas sigue siendo estándar
    if horas_semanales > HORARIO_ESTANDAR_SEMANAL:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return horas_semanales, clasificacion

def imprimir_ficha(fichas):
    # Recorro cada empleado para sacar su total, clasificarlo e imprimir su resumen
    for ficha in fichas:
        empleado = ficha[0]
        # Mando solo las horas (ficha[1:]) y recibo el total y la clasificación
        horas_semanales, clasificacion = clasificacion_horaria(ficha[1:])
        print(f"{empleado} | Horas semanales: {horas_semanales} | Clasificación: {clasificacion}")

# 3. Programa principal

# Matriz de prueba: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_trabajadas_empleado = [
    ["Pepito Perez", 5, 5, 4, 3, 2],
    ["Junita Hidalgo", 7, 6, 5, 4, 3],
    ["Manilo Fenisio", 8, 8, 8, 8, 8],
    ["Ismael Andante", 10, 12, 9, 11, 12],
]

# Valido toda la matriz primero; solo si está correcta imprimo las fichas
if validar_tipo_dato(horas_trabajadas_empleado):
    imprimir_ficha(horas_trabajadas_empleado)