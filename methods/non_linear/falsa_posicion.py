import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor

# Configuración para permitir sintaxis flexible (ej: 2x, x^2)
transformaciones = (standard_transformations + (implicit_multiplication_application, convert_xor))


def falsa_posicion_metodo(f, a, b, tol, max_iter):
    x = sp.symbols('x')
    expresion = parse_expr(f, transformations=transformaciones)

    f = sp.lambdify(x, expresion)

    iteracion = 0
    c_prev = None
    
    if f(a) * f(b) >= 0:
        return "f(a)·f(b) debe ser < 0. El intervalo no contiene una raíz."

    resultados = []

    while iteracion < max_iter:
        iteracion += 1
        fa_cur, fb_cur = f(a), f(b)

        if abs(fb_cur - fa_cur) < 1e-15:
            raise ValueError(f"f(b) - f(a) ≈ 0 en la iteración {iteracion}. El método no puede continuar.")

        c = b - fb_cur * (b - a) / (fb_cur - fa_cur)
        fc = f(c)

        if c_prev is not None:
            error_rel = abs((c - c_prev) / c) if c != 0 else abs(c - c_prev)
        else:
            error_rel = abs(b - a)

        resultados.append((iteracion, a, b, c, fc, error_rel))

        if error_rel < tol:
            return f"Convergencia alcanzada, raíz: {c}", resultados

        if f(a) * fc < 0:
            b = c
        else:
            a = c

        c_prev = c

    return f"Final de iteraciones alcanzado, raíz aproximada: {c}", resultados
