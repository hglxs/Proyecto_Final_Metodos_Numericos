# Importar clases
from .errores import error_abs, error_rel
from .raices import NewtonRaphson, MetodoSecante
from .interpolacion import lagrange
from .regresion import regresion_lineal
from .resultados import ResultadoNumerico
from .sistemas import factorizacion_lu
from .metodo_nuevo import euler_mejorado
from .validaciones import validar_iteraciones, validar_tolerancia, validar_entero_positivo, validar_numero_positivo

__version__ = "1.0.0"