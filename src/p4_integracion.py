import csv
import os
import matplotlib.pyplot as plt


def cargar_caudal(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            datos[int(fila["t_dias"])] = float(fila["caudal_m3s"])
    return datos


def trapecio_compuesto(y, h):
    # n = 12 tramos
    n = len(y) - 1
    suma = y[0] + y[n] + 2.0 * sum(y[1:n])
    return (h / 2.0) * suma


def simpson_13_compuesto(y, h):
    # 6 bloques de 2 tramos
    n = len(y) - 1
    total = 0.0
    for i in range(0, n, 2):
        total += (h / 3.0) * (y[i] + 4.0 * y[i + 1] + y[i + 2])
    return total


def simpson_38_compuesto(y, h):
    # 4 bloques de 3 tramos
    n = len(y) - 1
    total = 0.0
    for i in range(0, n, 3):
        total += (3.0 * h / 8.0) * (y[i] + 3.0 * y[i + 1] + 3.0 * y[i + 2] + y[i + 3])
    return total


def boole_n4_compuesto(y, h):
    # 3 bloques de 4 tramos (Newton-Cotes cerrada n=4)
    n = len(y) - 1
    total = 0.0
    for i in range(0, n, 4):
        total += (2.0 * h / 45.0) * (
            7.0 * y[i] + 32.0 * y[i + 1] + 12.0 * y[i + 2] + 32.0 * y[i + 3] + 7.0 * y[i + 4]
        )
    return total


def main():
    os.makedirs("results", exist_ok=True)
    datos = cargar_caudal("data/caudal_maule.csv")
    y = [datos[t] for t in range(0, 13)]
    h = 86400.0  # 1 dia en segundos

    v_trap = trapecio_compuesto(y, h) / 1e6
    v_s13 = simpson_13_compuesto(y, h) / 1e6
    v_s38 = simpson_38_compuesto(y, h) / 1e6
    v_boole = boole_n4_compuesto(y, h) / 1e6

    print("=== P4: Volumenes evacuados (t=0 a t=12 dias) ===")
    print(f"P4.1 Trapecio (12 tramos)     : {v_trap:.4f} Mm^3")
    print(f"P4.2 Simpson 1/3 (6 bloques)  : {v_s13:.4f} Mm^3")
    print(f"P4.3 Simpson 3/8 (4 bloques)  : {v_s38:.4f} Mm^3")
    print(f"P4.4 Newton-Cotes n=4 (3 blq) : {v_boole:.4f} Mm^3")

    # P4.5: Exceso respecto a caudal sin temporal (268.15 m^3/s por 12 dias)
    q_base = 268.15
    v_base = (q_base * 12.0 * h) / 1e6
    v_exceso = v_s13 - v_base
    cap_colbun = 1544.0
    pct_colbun = (v_exceso / cap_colbun) * 100.0

    print(f"\n=== P4.5: Comparacion con Embalse Colbun ({cap_colbun:.4f} Mm^3) ===")
    print(f"Volumen base (sin temporal)   : {v_base:.4f} Mm^3")
    print(f"Exceso Simpson 1/3            : {v_exceso:.4f} Mm^3")
    print(f"Porcentaje capacidad Colbun   : {pct_colbun:.4f}%")

    # Grafico de barras comparativo
    metodos = ["Trapecio", "Simpson 1/3", "Simpson 3/8", "Newton-Cotes n=4"]
    valores = [v_trap, v_s13, v_s38, v_boole]
    plt.figure(figsize=(7.5, 4.2))
    barras = plt.bar(metodos, valores, color=["#4a7c59", "#1d3557", "#457b9d", "#2a9d8f"])
    plt.ylim(2600, 2680)
    for b in barras:
        alt = b.get_height()
        plt.text(b.get_x() + b.get_width() / 2, alt + 1.5, f"{alt:.4f}", ha="center", fontsize=9)
    plt.title("Volumen Evacuado Rio Maule (22 jun - 4 jul 2023)")
    plt.ylabel("Volumen [Mm^3]")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("results/p4_volumenes_newton_cotes.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()