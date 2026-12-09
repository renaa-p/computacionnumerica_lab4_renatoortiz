# Evaluación Cálculo Numérico - Sistema Frontal de Junio 2023 en el Maule

- **Estudiantes:** Renato Alonso Ortiz Inostroza - Ignacio Andrés Urrea Osorio
- **Sección:** [2]
- **Asignatura:** Computación Numérica - Ingeniería Civil Informática (UCM)

## Descripción del problema y de los datos
Este laboratorio aplica métodos numéricos de interpolación polinomial (Newton, Vandermonde y Lagrange), diferenciación numérica (fórmulas centradas de 3 puntos) e integración compuesta de Newton-Cotes (Trapecio, Simpson 1/3, Simpson 3/8 y Boole $n=4$) a registros reales del evento hidrometeorológico ocurrido entre el 22 y el 26 de junio de 2023 en la Región del Maule:
- `data/lluvia_talca.csv`: precipitación acumulada $P(t)$ [mm] registrada cada 3 horas en Talca entre el 22 y el 25 de junio de 2023 ($t \in [0, 96]\text{ h}$), con un dato faltante en $t = 48\text{ h}$.
- `data/caudal_maule.csv`: caudal medio diario $Q(t)$ [$\text{m}^3/\text{s}$] del río Maule cerca de Constitución entre el 15 de junio y el 15 de julio de 2023 ($t \in [-7, 23]\text{ días}$).

## Estructura del repositorio
```text
computacionnumerica_lab4_renatoortiz/
├── README.md
├── informe.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv
│   └── caudal_maule.csv
├── src/
│   ├── p1_newton.py
│   ├── p2_vandermonde_lagrange.py
│   ├── p3_derivacion.py
│   ├── p4_integracion.py
│   └── p5_volumenes.py
└── results/
    ├── p1_interpolacion_newton.png
    ├── p2_peak_maule.png
    └── p4_volumenes_newton_cotes.png