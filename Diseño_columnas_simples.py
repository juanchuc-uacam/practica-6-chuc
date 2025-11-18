import os
import time
import math

# -----------------------------------------
# Funciones de cálculos hidráulicos
# -----------------------------------------

def velocidad(Q, D):
    A = math.pi * (D**2) / 4
    return Q / A

def perdidas_friccion(L, D, V, f=0.02, g=9.81):
    return f * (L/D) * (V**2 / (2*g))

def encontrar_diametro(Q, L, H):
    D = 0.05
    while D < 1.00:
        V = velocidad(Q, D)
        hf = perdidas_friccion(L, D, V)
        if hf <= H:
            return D, V, hf
        D += 0.001
    return None, None, None

# -----------------------------------------
# Funciones para interfaz visual
# -----------------------------------------

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print("╔════════════════════════════════════════╗")
    print("║   SISTEMA DE CÁLCULO DE TUBERÍAS       ║")
    print("║            (Interfaz Console GUI)      ║")
    print("╚════════════════════════════════════════╝\n")

def esperar():
    print("\nPresione ENTER para continuar...")
    input()

def interfaz():
    while True:
        limpiar()
        banner()
        print(" Menú principal")
        print("──────────────────────────────")
        print(" 1. Realizar cálculo")
        print(" 2. Acerca del programa")
        print(" 3. Salir")
        print("──────────────────────────────")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejecutar_calculo()
        elif opcion == "2":
            acerca()
        elif opcion == "3":
            limpiar()
            print("Gracias por utilizar el programa.")
            break
        else:
            print("Opción inválida.")
            esperar()

def ejecutar_calculo():
    limpiar()
    banner()
    print("Ingrese los datos del sistema:\n")

    try:
        Q = float(input("• Caudal Q (m³/s): "))
        L = float(input("• Longitud L (m): "))
        H = float(input("• Carga disponible H (m): "))
    except:
        print("\n❌ Error: ingrese solo números.")
        esperar()
        return

    limpiar()
    print("Calculando, por favor espere...\n")
    time.sleep(1.5)

    D, V, hf = encontrar_diametro(Q, L, H)

    limpiar()
    banner()
    print("RESULTADOS DEL CÁLCULO")
    print("────────────────────────────────────")
    if D is None:
        print("❌ No existe un diámetro que cumpla los requisitos.")
    else:
        print(f"• Diámetro óptimo:      {D:.3f} m")
        print(f"• Velocidad del flujo:  {V:.3f} m/s")
        print(f"• Pérdidas por fricción:{hf:.3f} m")
    print("────────────────────────────────────")

    esperar()

def acerca():
    limpiar()
    banner()
    print("Este programa calcula:")
    print("✔ Diámetro óptimo de tubería")
    print("✔ Velocidad del agua")
    print("✔ Pérdidas por fricción usando Darcy–Weisbach")
    print("\nCompatible con cualquier instalación de Python.")
    esperar()

# Ejecutar interfaz
interfaz()