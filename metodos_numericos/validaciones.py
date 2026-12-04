# Definir funciones
# VALIDACIÓN DE TOLERANCIA
def validar_tolerancia(tol):
    if tol < 0:
        raise ValueError("[ERROR] LA TOLERANCIA NO PUEDE SER NEGATIVA")
    return tol

# VALIDACIÓN DE ITERACIONES
def validar_iteraciones(max_iteraciones):
    if max_iteraciones <= 0:
        raise ValueError("[ERROR] EL MÁXIMO DE ITERACIONES DEBE SER MAYOR QUE CERO")
    return max_iteraciones

# VALIDAR NÚMERO ENTERO POSITIVO
def validar_entero_positivo(num):
    if num <= 0:
        raise ValueError("[ERROR] EL NÚMERO INGRESADO DEBE SER ENTERO POSITIVO")
    return num

# VALIDAR NÚMERO POSITIVO
def validar_numero_positivo(num):
    if num <= 0.0:
        raise ValueError("[ERROR] EL NÚMERO INGRESADO DEBE SER POSITIVO")
    return num