import csv
import os


def cargar_lluvia(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            val = fila["precipitacion_acumulada_mm"].strip()
            datos[int(fila["t_horas"])] = float(val) if val != "" else None
    return datos


def cargar_caudal(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            datos[int(fila["t_dias"])] = float(fila["caudal_m3s"])
    return datos


def derivada_central_3pts(f_menos_h, f_mas_h, h):
    return (f_mas_h - f_menos_h) / (2.0 * h)


def main():
    os.makedirs("results", exist_ok=True)
    lluvia = cargar_lluvia("data/lluvia_talca.csv")
    caudal = cargar_caudal("data/caudal_maule.csv")

    # P3.1: Intensidad de lluvia con h = 3 h
    tiempos_p = [6, 18, 30, 54, 78]
    h_p = 3.0
    intensidades = {}
    print("=== P3.1: Intensidad de lluvia P'(t) con h = 3 h ===")
    for t in tiempos_p:
        dp = derivada_central_3pts(lluvia[t - 3], lluvia[t + 3], h_p)
        intensidades[t] = dp
        print(f"t = {t:2d} h -> P'({t}) = {dp:.4f} mm/h")

    t_max_i = max(intensidades, key=intensidades.get)
    i_max = intensidades[t_max_i]
    print(f"Maxima intensidad: t = {t_max_i} h con {i_max:.4f} mm/h")

    # P3.2: P'(78) con h = 1 h usando dato adicional P(77)=141.5, P(79)=148.7
    p77, p79 = 141.5, 148.7
    dp78_h1 = derivada_central_3pts(p77, p79, 1.0)
    print(f"\n=== P3.2: P'(78) con h = 1 h ===")
    print(f"P'(78) [h=1 h] = {dp78_h1:.4f} mm/h vs P'(78) [h=3 h] = {intensidades[78]:.4f} mm/h")

    # P3.3: Conversion mayor intensidad a m^3/h sobre Talca (232 km^2)
    area_m2 = 232.0 * 1e6
    caudal_lluvia_m3h = (i_max / 1000.0) * area_m2
    print(f"\n=== P3.3: Volumen por hora sobre Talca ===")
    print(f"Caudal pluvial maximo = {caudal_lluvia_m3h:.4f} m^3/h")

    # P3.4: Derivada Q'(t) con h = 1 dia
    tiempos_q = [1, 2, 3, 4, 5, 6, 7]
    h_q = 1.0
    print(f"\n=== P3.4: Tasa de variacion del caudal Q'(t) con h = 1 dia ===")
    for t in tiempos_q:
        dq = derivada_central_3pts(caudal[t - 1], caudal[t + 1], h_q)
        print(f"t = {t} dias -> Q'({t}) = {dq:.4f} (m^3/s)/dia")


if __name__ == "__main__":
    main()