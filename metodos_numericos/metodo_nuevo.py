# >>> EULER MEJORADO
def euler_mejorado(f, t0, y0, tf, n):
    """
    • Resuelve la EDO dy/dt = f(t, y) mediante el Método de Euler Mejorado (Heun).
    • Retorna: (t_valores, y_valores, tabla_pasos)
    """
    if n <= 0 or not isinstance(n, int):
        raise ValueError("\n[ERROR] EL NÚMERO DE PASOS 'n' DEBE SER ENTERO POSITIVO")
    if tf <= t0:
        raise ValueError("\n[ERROR] EL TIEMPO FINAL 'tf' DEBE SER MAYOR QUE EL INICIAL 't0'")

    h = (tf - t0) / n
    t = float(t0)
    y = float(y0)

    t_valores = [t]
    y_valores = [y]
    tabla_pasos = [
        {
            "Paso": 0,
            "t": round(t, 6),
            "k1": None,
            "y_predictor": None,
            "k2": None,
            "y_corregido": round(y, 6)
        }
    ]

    for i in range(1, n + 1):
        k1 = f(t, y)
        y_pred = y + h * k1
        t_sig = t0 + i * h
        k2 = f(t_sig, y_pred)
        y_sig = y + (h / 2.0) * (k1 + k2)

        t = t_sig
        y = y_sig

        t_valores.append(t)
        y_valores.append(y)
        tabla_pasos.append(
            {
                "Paso": i,
                "t": round(t, 6),
                "k1": round(k1, 6),
                "y_predictor": round(y_pred, 6),
                "k2": round(k2, 6),
                "y_corregido": round(y, 6)
            }
        )
    
    return t_valores, y_valores, tabla_pasos