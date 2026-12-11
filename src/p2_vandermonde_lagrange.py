import csv
import math
import os
import matplotlib.pyplot as plt


def cargar_caudal(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            t = int(fila["t_dias"])
            datos[t] = float(fila["caudal_m3s"])
    return datos


def resolver_gauss(A, B):
    n = len(B)
    M = [fila[:] + [B[i]] for i, fila in enumerate(A)]
    for k in range(n):
        piv = max(range(k, n), key=lambda i: abs(M[i][k]))
        M[k], M[piv] = M[piv], M[k]
        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= factor * M[k][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        suma = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (M[i][n] - suma) / M[i][i]
    return x


def evaluar_polinomio(coef, t):
    # coef = [a3, a2, a1, a0]
    grado = len(coef) - 1
    return sum(coef[i] * (t ** (grado - i)) for i in range(len(coef)))


def evaluar_lagrange(xs, ys, t):
    n = len(xs)
    total = 0.0
    for i in range(n):
        li = 1.0
        for j in range(n):
            if i != j:
                li *= (t - xs[j]) / (xs[i] - xs[j])
        total += ys[i] * li
    return total


def dias_a_fecha_hora(t_dias):
    # t = 0 corresponde a 22 de junio a las 00:00
    dia_mes = 22 + int(math.floor(t_dias))
    fraccion = t_dias - math.floor(t_dias)
    horas_totales = fraccion * 24.0
    horas = int(math.floor(horas_totales))
    minutos = int(round((horas_totales - horas) * 60.0))
    if minutos == 60:
        horas += 1
        minutos = 0
    return f"{dia_mes} de junio a las {horas:02d}:{minutos:02d} h"


def main():
    os.makedirs("results", exist_ok=True)
    datos = cargar_caudal("data/caudal_maule.csv")

    # P2.1: Vandermonde 4x4 en S = {0, 1, 2, 3}
    xs = [0.0, 1.0, 2.0, 3.0]
    ys = [datos[int(t)] for t in xs]
    A = [[t**3, t**2, t, 1.0] for t in xs]
    coef = resolver_gauss(A, ys)

    print("=== P2.1: Coeficientes P3(t) = a3*t^3 + a2*t^2 + a1*t + a0 ===")
    print(f"a3 = {coef[0]:.4f}, a2 = {coef[1]:.4f}, a1 = {coef[2]:.4f}, a0 = {coef[3]:.4f}")

    # P2.2: Verificacion Lagrange vs Vandermonde en t = 2.5
    v_25 = evaluar_polinomio(coef, 2.5)
    l_25 = evaluar_lagrange(xs, ys, 2.5)
    print(f"\n=== P2.2: Evaluacion en t = 2.5 ===")
    print(f"Vandermonde P3(2.5) = {v_25:.4f} m^3/s")
    print(f"Lagrange    P3(2.5) = {l_25:.4f} m^3/s")

    # P2.3: Derivada P3'(t) = 3*a3*t^2 + 2*a2*t + a1 = 0
    A_d = 3.0 * coef[0]
    B_d = 2.0 * coef[1]
    C_d = coef[2]
    disc = B_d**2 - 4.0 * A_d * C_d
    r1 = (-B_d - math.sqrt(disc)) / (2.0 * A_d)
    r2 = (-B_d + math.sqrt(disc)) / (2.0 * A_d)
    t_star = r1 if 0.0 <= r1 <= 3.0 else r2
    q_max = evaluar_polinomio(coef, t_star)

    print(f"\n=== P2.3: Peak con P3(t) ===")
    print(f"Raices de P3'(t)=0: r1 = {r1:.4f}, r2 = {r2:.4f}")
    print(f"t* elegido        : {t_star:.4f} dias ({dias_a_fecha_hora(t_star)})")
    print(f"Caudal maximo P3  : {q_max:.4f} m^3/s")

    # P2.4: Polinomio grado 2 en S = {1, 2, 3}
    xs2 = [1.0, 2.0, 3.0]
    ys2 = [datos[int(t)] for t in xs2]
    A2 = [[t**2, t, 1.0] for t in xs2]
    coef2 = resolver_gauss(A2, ys2)
    t_star2 = -coef2[1] / (2.0 * coef2[0])
    q_max2 = evaluar_polinomio(coef2, t_star2)

    print(f"\n=== P2.4: Peak con P2(t) en S={{1,2,3}} ===")
    print(f"Coeficientes P2   : b2={coef2[0]:.4f}, b1={coef2[1]:.4f}, b0={coef2[2]:.4f}")
    print(f"t2*               : {t_star2:.4f} dias ({dias_a_fecha_hora(t_star2)})")
    print(f"Caudal maximo P2  : {q_max2:.4f} m^3/s")

    # Grafico comparativo
    ts = [0.05 * k for k in range(61)]
    p3_vals = [evaluar_polinomio(coef, t) for t in ts]
    ts2 = [1.0 + 0.05 * k for k in range(41)]
    p2_vals = [evaluar_polinomio(coef2, t) for t in ts2]

    plt.figure(figsize=(8, 4.5))
    plt.plot(ts, p3_vals, label="P3(t) Grado 3 (S={0,1,2,3})", color="navy")
    plt.plot(ts2, p2_vals, "--", label="P2(t) Grado 2 (S={1,2,3})", color="teal")
    plt.scatter(xs, ys, color="black", zorder=5, label="Datos Tabla 2")
    plt.scatter([t_star], [q_max], color="crimson", zorder=6, label=f"Peak P3: {q_max:.2f} m3/s (t={t_star:.2f})")
    plt.scatter([t_star2], [q_max2], color="darkorange", zorder=6, label=f"Peak P2: {q_max2:.2f} m3/s (t={t_star2:.2f})")
    plt.title("Estimacion del Peak de Crecida - Rio Maule")
    plt.xlabel("Tiempo t [dias desde 22 jun 00:00]")
    plt.ylabel("Caudal Q(t) [m^3/s]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/p2_peak_maule.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()