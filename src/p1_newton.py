import csv
import os
import matplotlib.pyplot as plt


def cargar_lluvia(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            t = float(fila["t_horas"])
            val = fila["precipitacion_acumulada_mm"].strip()
            datos[t] = float(val) if val != "" else None
    return datos


def tabla_diferencias_divididas(x, y):
    n = len(x)
    dd = [[0.0] * n for _ in range(n)]
    for i in range(n):
        dd[i][0] = y[i]
    for j in range(1, n):
        for i in range(n - j):
            dd[i][j] = (dd[i + 1][j - 1] - dd[i][j - 1]) / (x[i + j] - x[i])
    return dd


def evaluar_newton_progresivo(x, dd, t_eval):
    n = len(x)
    resultado = dd[0][0]
    producto = 1.0
    for j in range(1, n):
        producto *= (t_eval - x[j - 1])
        resultado += dd[0][j] * producto
    return resultado


def evaluar_newton_regresivo(x, dd, t_eval):
    n = len(x)
    resultado = dd[n - 1][0]
    producto = 1.0
    for j in range(1, n):
        producto *= (t_eval - x[n - j])
        resultado += dd[n - 1 - j][j] * producto
    return resultado


def main():
    os.makedirs("results", exist_ok=True)
    datos = cargar_lluvia("data/lluvia_talca.csv")

    # P1.1: 5 nodos S = {39, 42, 45, 51, 54}
    nodos_4 = [39.0, 42.0, 45.0, 51.0, 54.0]
    y_4 = [datos[t] for t in nodos_4]
    dd_4 = tabla_diferencias_divididas(nodos_4, y_4)

    print("=== P1.1: Tabla de Diferencias Divididas (Orden 4) ===")
    for i in range(len(nodos_4)):
        fila_str = [f"{nodos_4[i]:5.1f}"]
        for j in range(len(nodos_4) - i):
            fila_str.append(f"{dd_4[i][j]:10.4f}")
        print(" | ".join(fila_str))

    # P1.2: Evaluacion en t = 48
    t_obj = 48.0
    p48_reg = evaluar_newton_regresivo(nodos_4, dd_4, t_obj)
    p48_prog = evaluar_newton_progresivo(nodos_4, dd_4, t_obj)
    print(f"\n=== P1.2: Estimacion P(48) ===")
    print(f"Newton regresivo : {p48_reg:.4f} mm")
    print(f"Newton progresivo: {p48_prog:.4f} mm")

    # P1.3: Agregar nodo t = 57 para estimar error
    nodos_5 = [39.0, 42.0, 45.0, 51.0, 54.0, 57.0]
    y_5 = [datos[t] for t in nodos_5]
    dd_5 = tabla_diferencias_divididas(nodos_5, y_5)
    prod = 1.0
    for xi in nodos_4:
        prod *= (t_obj - xi)
    error_est = dd_5[0][5] * prod
    print(f"\n=== P1.3: Error estimado con nodo t=57 ===")
    print(f"f[x0,...,x5]   = {dd_5[0][5]:.6f}")
    print(f"Error estimado = {error_est:.4f} mm")

    # P1.4: Comparacion con valor real P(48) = 82.4 mm
    p48_real = 82.4
    error_real = p48_real - p48_reg
    error_abs = abs(error_real)
    error_rel = error_abs / p48_real
    print(f"\n=== P1.4: Comparacion con respaldo real ({p48_real} mm) ===")
    print(f"Error real (P_real - P_est): {error_real:.4f} mm")
    print(f"Error absoluto             : {error_abs:.4f} mm")
    print(f"Error relativo             : {error_rel:.4f} ({error_rel*100:.4f}%)")

    # Grafico en results/
    ts = [39 + 0.25 * k for k in range(int((57 - 39) / 0.25) + 1)]
    ps = [evaluar_newton_regresivo(nodos_4, dd_4, t) for t in ts]
    plt.figure(figsize=(8, 4.5))
    plt.plot(ts, ps, label="Polinomio Newton Grado 4", color="navy")
    plt.scatter(nodos_4, y_4, color="steelblue", zorder=5, label="Nodos usados")
    plt.scatter([48], [p48_reg], color="darkorange", zorder=6, label=f"Estimado P(48)={p48_reg:.2f} mm")
    plt.scatter([48], [p48_real], color="crimson", marker="x", s=80, zorder=7, label=f"Real P(48)={p48_real:.2f} mm")
    plt.title("Interpolacion de Newton - Lluvia acumulada en Talca")
    plt.xlabel("Tiempo t [h]")
    plt.ylabel("Precipitacion acumulada P(t) [mm]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/p1_interpolacion_newton.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()