import csv


def cargar_lluvia(ruta_csv):
    datos = {}
    with open(ruta_csv, mode="r", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            val = fila["precipitacion_acumulada_mm"].strip()
            datos[int(fila["t_horas"])] = float(val) if val != "" else None
    return datos


def main():
    lluvia = cargar_lluvia("data/lluvia_talca.csv")

    # P5.1: Volumen total caido en Talca (P(96) = 155.8 mm, A = 232 km^2)
    p96 = lluvia[96]
    area_m2 = 232.0 * 1e6
    vol_m3 = (p96 / 1000.0) * area_m2
    piscinas = vol_m3 / 2500.0

    print("=== P5.1: Volumen total llovido sobre Talca ===")
    print(f"Volumen total     : {vol_m3:.4f} m^3 ({vol_m3/1e6:.4f} Mm^3)")
    print(f"Piscinas olimpicas: {piscinas:.4f} piscinas")

    # P5.2: Lluvia diaria el 23 y 24 de junio con P(48) estimado vs real
    p24 = lluvia[24]
    p72 = lluvia[72]
    p48_est = 82.9100
    p48_real = 82.4000

    lluvia_23_est = p48_est - p24
    lluvia_24_est = p72 - p48_est

    lluvia_23_real = p48_real - p24
    lluvia_24_real = p72 - p48_real

    dif_23 = lluvia_23_real - lluvia_23_est
    dif_24 = lluvia_24_real - lluvia_24_est

    print("\n=== P5.2: Lluvia diaria 23 y 24 de junio ===")
    print(f"Con P(48) estimado ({p48_est:.4f} mm): 23 jun = {lluvia_23_est:.4f} mm | 24 jun = {lluvia_24_est:.4f} mm")
    print(f"Con P(48) real     ({p48_real:.4f} mm): 23 jun = {lluvia_23_real:.4f} mm | 24 jun = {lluvia_24_real:.4f} mm")
    print(f"Cambio diario (real - est): 23 jun = {dif_23:+.4f} mm | 24 jun = {dif_24:+.4f} mm")


if __name__ == "__main__":
    main()