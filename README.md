# PROYECTO FINAL • BIBLIOTECA Y APLICACIÓN DE MÉTODOS NUMÉRICOS
## • Objetivo
Aplicación modular en Python que integra métodos numéricos clásicos (ecuaciones no lineales, sistemas lineales, interpolación y regresión) junto con el **Método de Euler Mejorado (Heun)** para resolver ecuaciones diferenciales ordinarias de primer orden.

## • Estructura del proyecto
~~~txt
Proyecto_final/
├── main.py
├── metodos_numericos/
│   ├── __init__.py
│   ├── errores.py
│   ├── validaciones.py
│   ├── resultados.py
│   ├── raices.py
│   ├── interpolacion.py
│   ├── regresion.py
│   ├── sistemas.py
│   └── metodo_nuevo.py
├── datos/
├── salidas/
├── pruebas/
│   └── test_proyecto.py
├── .gitignore
├── README.md
└── requirements.txt
~~~

## • Instalación y Ejecución
1. Crear y activar entorno virtual:
~~~bash
python3 -m venv .venv
source .venv/bin/activate
~~~

2. Instalar dependencias:
~~~bash
pip install -r requirements.txt
~~~

3. Ejecutar aplicación:
~~~bash
python3 main.py
~~~

4. Ejecutar pruebas automatizadas:
~~~bash
python3 -m unittest pruebas/test_proyecto.py
~~~