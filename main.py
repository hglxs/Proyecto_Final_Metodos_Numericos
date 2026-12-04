# Importar librerías
import os
import math
import pandas as pd
import matplotlib.pyplot as plt
from metodos_numericos import (
    NewtonRaphson,
    MetodoSecante,
    ResultadoNumerico,
    lagrange,
    regresion_lineal,
    euler_mejorado,
    factorizacion_lu,
    validar_tolerancia,
    validar_iteraciones,
    validar_entero_positivo
)

os.makedirs("salidas", exist_ok=True)

# ===== FUNCIONES AUXILIARES =====
# >>> MENÚ DE OPCIONES: muestra al usuario las opciones que tiene disponibles
def menu_opciones():
    print(f"\n{"="*50}")
    print("         SISTEMA DE MÉTODOS NUMÉRICOS")
    print("="*50)
    print("1. Método de Ecuaciones No Lineales")
    print("2. Método Sistemas de Ecuaciones")
    print("3. Método de Interpolación")
    print("4. Método de Regresión o Aproximación")
    print("5. Método Nuevo (Euler Mejorado)")
    print("6. Consultar historial")
    print("7. Exportar resultados")
    print("8. Salir del Programa")
    print("\nIngresa el número de la opción que deseas (1-8)")

# >>> GRAFICAR CONVERGENCIA
def graficar_convergencia(resultado, nombre_archivo, titulo):
    if not resultado.iteraciones:
        return

    numeros = [item["Número"] for item in resultado.iteraciones]
    errores = [item["Error"] for item in resultado.iteraciones]
    plt.figure(figsize=(8, 5))
    plt.plot(numeros, errores, marker="o", linestyle = "-", color = "navy")
    plt.yscale("log")
    plt.title(f"Convergencia - {titulo}")
    plt.xlabel("Iteración")
    plt.ylabel("Error absoluto (escala log)")
    plt.grid(True)
    ruta = f"salidas/{nombre_archivo}.png"
    plt.savefig(ruta)
    plt.show()
    print(f"\n[GRÁFICA GUARDADA]: {ruta}")

# >>> GRAFICAR EDO
def graficar_edo(t_vals, y_vals, y_exacta, titulo, ylabel, nombre_archivo):
    plt.figure(figsize=(8, 5))
    plt.plot(t_vals, y_vals, "o-", color="darkorange", label="Euler Mejorado (Heun)")
    if y_exacta is not None:
        plt.plot(t_vals, y_exacta, "--", color="navy", label="Solución Analítica")
    plt.title(titulo)
    plt.xlabel("Tiempo t")
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True)
    ruta = f"salidas/{nombre_archivo}.png"
    plt.savefig(ruta)
    plt.show()
    print(f"\n[GRÁFICA GUARDADA]: {ruta}")

# ===== FUNCIONES DE ACCIÓN =====
# >>> ECUACIONES NO LINEALES
def ejecutar_no_lineales():
    f = lambda x: x**3 - x - 2
    df = lambda x: 3*x**2 - 1
    print("\n===== ECUACIONES NO LINEALES =====\nf(x) = x³ - x - 2")
    sub = input("1) Newton-Raphson\n2) Secante\n[OPCIÓN]: ").strip()

    try:
        tol = validar_tolerancia(float(input("Tolerancia (ej. 1e-6): ")))
        iteraciones_maximas = validar_iteraciones(int(input("Máximo de iteraciones (ej. 50): ")))

        if sub == "1":
            x0 = float(input("\nIngresa el valor inicial 'x0': "))
            res = NewtonRaphson(f, df, tol, iteraciones_maximas).resolver(x0)
            metodo = "Newton-Raphson"

        elif sub == "2":
            x0 = float(input("\nIngresa el valor inicial 'x0': "))
            x1 = float(input("Ingresa el segundo valor 'x1': "))
            res = MetodoSecante(f, tol, iteraciones_maximas).resolver(x0, x1)
            metodo = "Secante"

        else:
            print("\n[ERROR] SUB-OPCIÓN INVÁLIDA...")
            return None

        print(f"\nRESULTADO: {res.ultima_aproximacion()} | Iteraciones: {len(res.iteraciones)} | {res.mensaje}")
        print(pd.DataFrame(res.iteraciones).to_string(index=False))

        if input("\n¿Generar gráfica de convergencia? [S / N]: ").strip().upper() == "S":
            graficar_convergencia(res, f"grafica_{metodo.lower()}", metodo)

        return {
            "Método": metodo,
            "Entrada": f"tol = {tol}",
            "Resultado": round(res.ultima_aproximacion(), 6) if res.ultima_aproximacion is not None else "N/A",
            "Iteraciones/Pasos": len(res.iteraciones),
            "Error": round(res.iteraciones[-1]["Error"], 8) if res.iteraciones else "N/A",
            "Estado": "Convergió" if res.convergio else "No Convergió"
        }
    
    except Exception as e:
         print(f"[ERROR]: {e}")
         return None

# >>> SISTEMAS DE ECUACIONES (FACTORIZACIÓN LU)
def ejecutar_sistemas():
    print("\n===== SISTEMAS LINEALES: FACTORIZACIÓN LU =====")
    print("1) Problema aplicado 2: Balance de fuerzas en armadura estática (3x3)")
    print("2) Capturar sistema lineal personalizado (n x n)")
    sub = input("[OPCIÓN]: ").strip()

    try:
        if sub == "1":
            c = math.cos(math.radians(45))
            A = [
                [-c, c, 0.0],
                [-c, -c, 0.0],
                [0.0, c, 1.0],
            ]
            b = [-2.0, 10.0, 0.0]
            etiquetas = ["F_AB (kN)", "F_BC (kN)", "F_AC (kN)"]
            entrada_desc = "Armaduras estáticas 3x3 (P = 10kN, H = 2kN)"

        elif sub == "2":
            n = validar_entero_positivo(int(input("Dimesión 'n' de la matriz cuadrada: ")))
            A = []
            for i in range(n):
                fila = [float(v) for v in input(f"Fila {i+1} (separada por espacios): ").split()]
                A.append(fila)

            b = [float(v) for v in input("Vector 'b' (separado por espacios): ").split()]
            etiquetas = [f"x_{i+1}" for i in range(n)]
            entrada_desc = f"Sistema personalizado {n} x {n}"

        else:
            print("\n[ERROR] SUB-OPCIÓN INVÁLIDA...")
            return None

        x,L,U = factorizacion_lu(A, b)
        print("\nMatriz 'L':")
        print(pd.DataFrame(L).round(4).to_string(index=False, header=False))
        print("\nMatriz 'U':")
        print(pd.DataFrame(U).round(4).to_string(index=False, header=False))
        print("\nSolución del sistema:")

        for nombre, val in zip(etiquetas, x):
            tipo = ""
            if sub == "1":
                tipo = " (Compresión)" if val < 0 else " (Tensión)"
            print(f"  {nombre} = {val:.6f}{tipo}")

        res_str = ", ".join(f"{val:.4f}" for val in x)
        return {
            "Método": "Factorización LU",
            "Entrada": entrada_desc,
            "Resultado": f"[{res_str}]",
            "Iteraciones/Pasos": len(A),
            "Error": 0.0,
            "Estado": "Éxito",
        }

    except Exception as e:
        print(f"[ERROR]: {e}")
        return None

# >>> INTERPOLACIÓN DE LAGRANGE:
def ejecutar_interpolacion():
    print("\n===== INTERPOLACIÓN DE LAGRANGE =====")
    try:
        x_datos = [float(v) for v in input("Valores de 'X' (separados por espacios): ").split()]
        y_datos = [float(v) for v in input("Valores de 'Y' (separados por espacios): ").split()]

        x_eval = float(input("Punto 'x' a evaluar: "))
        y_eval = lagrange(x_datos, y_datos, x_eval)
        print(f"\nResultado: P({x_eval}) = {y_eval:.6f}")

        return {
            "Método": "Interpolación Lagrange",
            "Entrada": f"x_eval={x_eval}",
            "Resultado": round(y_eval, 6),
            "Iteraciones/Pasos": len(x_datos),
            "Error": "N/A",
            "Estado": "Éxito",
        }
    
    except Exception as e:
        print(f"[ERROR] {e}")
        return None

# >>> REGRESIÓN LINEAL:
def ejecutar_regresion():
    print("\n===== REGRESIÓN LINEAL =====")
    try:
        x_datos = [float(v) for v in input("Valores de 'X' (separados por espacios): ").split()]
        y_datos = [float(v) for v in input("Valores de 'Y' (separados por espacios): ").split()]
        m, b = regresion_lineal(x_datos, y_datos)
        print(f"\nRecta ajustada: y = {m:.6f}x + {b:.6f}")
        return {
            "Método": "Regresión Lineal",
            "Entrada": f"n={len(x_datos)} puntos",
            "Resultado": f"m={m:.4f}, b={b:.4f}",
            "Iteraciones/Pasos": len(x_datos),
            "Error": "N/A",
            "Estado": "Éxito",
        }
    
    except Exception as e:
        print(f"[ERROR] {e}")
        return None

# >>> MÉTODO NUEVO (EULER MEJORADO)
def ejecutar_metodo_nuevo():
    print("\n===== MÉTODO NUEVO: EULER MEJORADO =====")
    print("1) Ejercicio Sencillo: dy/dt = y - t^2 + 1, y(0)=0.5, t in [0, 2], n=10")
    print("2) Problema Aplicado 1: Carga de capacitor RC (V=480V, R=25 Ohm, C=0.04 F)")
    sub = input("[OPCIÓN]: ").strip()

    try:
        if sub == "1":
            f = lambda t, y: y - t**2 + 1
            sol_exacta = lambda t: (t + 1) ** 2 - 0.5 * math.exp(t)
            t0, y0, tf, n = 0.0, 0.5, 2.0, 10
            titulo = "Ejercicio Sencillo - Euler Mejorado"
            ylabel = "y(t)"
            archivo = "grafica_euler_sencillo"
            nombre_reg = "Euler Mejorado (Sencillo)"

        elif sub == "2":
            V_fuente = float(input("Voltaje de fuente V (default 480): ") or 480.0)
            R = validar_entero_positivo(float(input("Resistencia R en Ohm (default 25): ") or 25.0))
            C = validar_entero_positivo(float(input("Capacitancia C en F (default 0.04): ") or 0.04))
            
            tf = validar_entero_positivo(float(input("Tiempo final tf en s (default 5): ") or 5.0))
            n = validar_entero_positivo(int(input("Número de subintervalos n (default 25): ") or 25))

            tau = R * C
            f = lambda t, v: (V_fuente - v) / tau
            sol_exacta = lambda t: V_fuente * (1.0 - math.exp(-t / tau))
            t0, y0 = 0.0, 0.0
            titulo = f"Carga de Capacitor RC (tau={tau:.2f}s) - Euler Mejorado"
            ylabel = "Voltaje Vc (V)"
            archivo = "grafica_euler_capacitor_rc"
            nombre_reg = "Euler Mejorado (Circuito RC)"

        else:
            print("[ERROR] Subopción inválida.")
            return None

        t_vals, y_vals, tabla = euler_mejorado(f, t0, y0, tf, n)
        y_ex_vals = [sol_exacta(t) for t in t_vals]

        df_pasos = pd.DataFrame(tabla)
        df_pasos["Exacta"] = [round(v, 6) for v in y_ex_vals]
        df_pasos["Error_Abs"] = [round(abs(a - b), 6) for a, b in zip(y_vals, y_ex_vals)]

        print("\nTabla de pasos (Euler Mejorado vs Exacta):")
        print(df_pasos.to_string(index=False))

        err_final = abs(y_vals[-1] - y_ex_vals[-1])
        err_rel = (err_final / abs(y_ex_vals[-1])) * 100 if y_ex_vals[-1] != 0 else 0.0
        print(f"\nValor final aproximado: {y_vals[-1]:.6f} | Exacto: {y_ex_vals[-1]:.6f}")
        print(f"Error absoluto final: {err_final:.6f} | Error relativo: {err_rel:.4f}%")

        if input("\n¿Generar gráfica comparativa? [S/N]: ").strip().upper() == "S":
            graficar_edo(t_vals, y_vals, y_ex_vals, titulo, ylabel, archivo)

        return {
            "Método": nombre_reg,
            "Entrada": f"[{t0}, {tf}], n={n}",
            "Resultado": round(y_vals[-1], 6),
            "Iteraciones/Pasos": n,
            "Error": round(err_final, 6),
            "Estado": "Éxito",
        }
    
    except Exception as e:
        print(f"[ERROR] {e}")
        return None

# >>> CONSULTAR HISTORIAL:
def consultar_historial(historial):
    if not historial:
        print("\n...[EL HISTORIAL DE REGISTROS SE ENCUENTRA VACÍO]...")
        return
    print("\n===== HISTORIAL DE EJECUCIONES =====")
    print(pd.DataFrame(historial).to_string(index=False))

# >>> EXPORTAR LOS RESULTADOS:
def exportar_resultados(historial):
    if not historial:
        print("\n...[NO HAY REGISTROS EN EL HISTORIAL PARA EXPORTAR]...")
        return
    ruta = "salidas/Resultados.csv"
    pd.DataFrame(historial).to_csv(ruta, index=False)
    print(f"\n[ÉXITO] Resultados exportados correctamente a '{ruta}'")

# ===== MAIN DEL PROGRAMA =====
# >>> main
def main():
    historial = []
    registro = None

    while True:
        menu_opciones()
        opcion = input("[OPCIÓN]: ").strip()

        if opcion == "1":
            registro = ejecutar_no_lineales()

        elif opcion == "2":
            registro = ejecutar_sistemas()
            
        elif opcion == "3":
            registro = ejecutar_interpolacion()

        elif opcion == "4":
            registro = ejecutar_regresion()

        elif opcion == "5":
            registro = ejecutar_metodo_nuevo()

        elif opcion == "6":
            consultar_historial(historial)

        elif opcion == "7":
            exportar_resultados(historial)

        elif opcion == "8":
            print("\n...[SALIENDO DEL PROGRAMA]...")
            break

        else:
            print("\n[ERROR]... LA OPCIÓN INGRESADA ES INVÁLIDA... POR FAVOR VUÉLVE A INTENTARLO...")

        if registro is not None:
            historial.append(registro)

# ===== INICIO DEL PROGRAMA =====
if __name__ == "__main__":
    main()