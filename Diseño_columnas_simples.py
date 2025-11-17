import math

# ----------------------------------------------------------
# FUNCIONES HIDRÁULICAS
# ----------------------------------------------------------

def velocidad(Q, D):
    """Calcula la velocidad usando Q = VA"""
    A = math.pi * (D**2) / 4
    return Q / A

def perdidas_por_friccion(Q, D, L, f=0.02):
    """Cálculo de pérdidas con Darcy–Weisbach"""
    V = velocidad(Q, D)
    g = 9.81
    hf = f * (L / D) * (V**2 / (2*g))
    return hf

def encontrar_diametro(Q, L, H):
    """Iteración simple para encontrar el diámetro"""
    D = 0.02  # 2 cm inicial
    while D < 1.0:
        hf = perdidas_por_friccion(Q, D, L)
        if hf <= H:
            return D, velocidad(Q, D), hf
        D += 0.001
    return None, None, None

# ----------------------------------------------------------
# INTERFAZ DE CONSOLA (SIN TKINTER, SIN STREAMLIT)
# ----------------------------------------------------------

def interfaz_consola():
    print("==============================================")
    print("   DISEÑO DE COLUMNAS SIMPLES EN HIDRÁULICA   ")
    print("       Interfaz de Usuario en Consola         ")
    print("==============================================\n")

    try:
        Q = float(input("Ingrese el caudal Q (m³/s): "))
        L = float(input("Ingrese la longitud L (m): "))
        H = float(input("Ingrese la carga disponible H (m): "))
    except ValueError:
        print("\nERROR: Ingrese solo valores numéricos.")
        return