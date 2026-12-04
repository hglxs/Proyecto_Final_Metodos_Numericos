# >>> Factorización LU
def factorizacion_lu(A, b):
    """
    Resuelve el sistema lineal Ax = b mediante Factorización LU (Doolittle).
    Retorna: (x, L, U)
    """
    if not A or not b:
        raise ValueError("[ERROR] LA MATRIZ 'A'  Y EL VECTOR 'b' NO PUEDEN ESTAR VACÍOS")

    n = len(A)
    if any(len(fila) != n for fila in A):
        raise ValueError("[ERROR] LA MATRIZ 'A' DEBE SER CUADRADA (n x n)")

    if len(b) != n:
        raise ValueError("[ERROR] LA LONGITUD DEL VECTOR 'b' DEBE COINCIDIR CON EL TAMAÑO DE 'A'")

    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]

    for i in range(n):
        L[i][i] = 1.0

        # Calcular fila i de U
        for k in range(i, n):
            suma = sum(L[i][j] * U[j][k] for j in range(i))
            U[i][k] = float(A[i][k]) - suma

        if abs(U[i][i]) < 1e-12:
            raise ValueError(f"\nPIVOTE NULO O CERCANO A CERO EN 'U[{i}][{i}]'...\nEL SISTEMA NO TIENE SOLUCIÓN ÚNICA O REQUIERE PIVOTEO...")

        # Calcular columna i de L
        for k in range(i + 1, n):
            suma = sum(L[k][j] * U[j][i] for j in range(i))
            L[k][i] = (float(A[k][i]) - suma) / U[i][i]

    # Sustitución hacia adelante: L * y = b
    y = [0.0] * n
    for i in range(n):
        suma = sum(L[i][j] * y[j] for j in range(i))
        y[i] = float(b[i] - suma)
        
    # Sustitución hacia atrás: U * x = y
    x = [0.0] * n
    for i in range(n-1, -1, -1):
        suma = sum(U[i][j] * x[j] for j in range(i+1, n))
        x[i] = (y[i] - suma) / U[i][i]

    return x, L, U