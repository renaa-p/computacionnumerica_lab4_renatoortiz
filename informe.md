---
Este archivo contiene exactamente los mismos resultados a 4 decimales que imprimen los scripts (`±0.0001`), todas las tablas Markdown, fórmulas, interpretaciones y la tabla de prompts exigida por los criterios **T3–T9**, **H1** y **H2**:

```markdown
# Informe Laboratorio 4: Sistema Frontal de Junio 2023 en el Maule

**Nombre:** Renato Alonso Ortiz Inostroza | **RUT:** 21859907-9 | **Sección:** s2

---

## Pregunta 1: Recuperar el dato perdido (Interpolación de Newton)

### 1.1 Tabla de diferencias divididas hasta orden 4
Para los 5 nodos no equiespaciados $S = \{39, 42, 45, 51, 54\}\text{ h}$, la diferencia dividida de orden $k$ se define recursivamente como:
$$f[x_i, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]}{x_{i+k} - x_i}$$

Reemplazando los valores de $P(t)$ de la Tabla 1:
- **Orden 1:** $f[39,42] = \frac{77.1 - 74.4}{42 - 39} = 0.9000\text{ mm/h}$; $f[42,45] = \frac{78.4 - 77.1}{45 - 42} = 0.4333\text{ mm/h}$; $f[45,51] = \frac{90.6 - 78.4}{51 - 45} = 2.0333\text{ mm/h}$; $f[51,54] = \frac{96.8 - 90.6}{54 - 51} = 2.0667\text{ mm/h}$.
- **Orden 2:** $f[39,42,45] = \frac{0.4333 - 0.9000}{6} = -0.0778$; $f[42,45,51] = \frac{2.0333 - 0.4333}{9} = 0.1778$; $f[45,51,54] = \frac{2.0667 - 2.0333}{9} = 0.0037$.
- **Orden 3:** $f[39,42,45,51] = \frac{0.1778 - (-0.0778)}{12} = 0.0213$; $f[42,45,51,54] = \frac{0.0037 - 0.1778}{12} = -0.0145$.
- **Orden 4:** $f[39,42,45,51,54] = \frac{-0.0145 - 0.0213}{15} = -0.0024$.

| $i$ | $t_i$ [h] | $P(t_i)$ [mm] | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 39.0 | 74.4000 | 0.9000 | -0.0778 | 0.0213 | -0.0024 |
| 1 | 42.0 | 77.1000 | 0.4333 | 0.1778 | -0.0145 | — |
| 2 | 45.0 | 78.4000 | 2.0333 | 0.0037 | — | — |
| 3 | 51.0 | 90.6000 | 2.0667 | — | — | — |
| 4 | 54.0 | 96.8000 | — | — | — | — |

**Interpretación:** La tabla muestra un aumento pronunciado en las diferencias divididas de primer orden a partir de $t = 45\text{ h}$ (pasando de $0.4333\text{ mm/h}$ a $2.0333\text{ mm/h}$), lo que evidencia una reactivación de la precipitación durante la madrugada del 24 de junio.

### 1.2 Elección de fórmula y estimación de $P(48)$
Calculando la distancia de $t = 48\text{ h}$ a los extremos del soporte: $|48 - x_0| = |48 - 39| = 9\text{ h}$ y $|48 - x_4| = |48 - 54| = 6\text{ h}$. Como $t = 48\text{ h}$ está más cerca de $x_4 = 54\text{ h}$, se utiliza la **fórmula regresiva de Newton**:
$$N_4(t) = f[x_4] + f[x_3, x_4](t - x_4) + f[x_2, x_3, x_4](t - x_4)(t - x_3) + f[x_1, x_2, x_3, x_4](t - x_4)(t - x_3)(t - x_2) + f[x_0, x_1, x_2, x_3, x_4](t - x_4)(t - x_3)(t - x_2)(t - x_1)$$

Reemplazando $t = 48\text{ h}$:
$$N_4(48) = 96.8000 + (2.0667)(-6) + (0.0037)(18) + (-0.0145)(54) + (-0.0024)(324) = 82.9100\text{ mm}$$

**¿Cambiaría el resultado si usara la otra fórmula?** No cambiaría. Por el teorema de unicidad del polinomio interpolador, existe un único polinomio de grado $\le 4$ que interpola los 5 puntos; las formas progresiva y regresiva son solo reordenamientos algebraicos distintos del mismo polinomio y entregan exactamente $82.9100\text{ mm}$.

**Interpretación:** Se estima que a las 00:00 del 24 de junio ($t = 48\text{ h}$) la estación de Talca acumulaba $82.9100\text{ mm}$ de lluvia, situándose coherentemente entre los $78.4000\text{ mm}$ ($t=45\text{ h}$) y los $90.6000\text{ mm}$ ($t=51\text{ h}$).

### 1.3 Estimación del error agregando $t = 57\text{ h}$
Incorporando el nodo $x_5 = 57\text{ h}$ ($P(57) = 102.2\text{ mm}$), se obtiene la diferencia dividida de orden 5: $f[x_0, \dots, x_5] = 0.0001715 \approx 0.0002$. Aplicando la fórmula del error estimado:
$$E_{\text{est}}(48) = f[x_0, \dots, x_5]\prod_{i=0}^{4}(48 - x_i) = (0.0001715)(9)(6)(3)(-3)(-6) = (0.0001715)(2916) = 0.5000\text{ mm}$$

**Interpretación:** El término de quinto orden sugiere que la interpolación de grado 4 presenta una discrepancia estimada de $0.5000\text{ mm}$ respecto a un ajuste de mayor grado en $t = 48\text{ h}$.

### 1.4 Comparación con el valor real ($P(48) = 82.4\text{ mm}$)
- **Error real:** $E_{\text{real}} = P_{\text{real}}(48) - N_4(48) = 82.4000 - 82.9100 = -0.5100\text{ mm}$.
- **Error absoluto:** $|E_{\text{real}}| = |82.4000 - 82.9100| = 0.5100\text{ mm}$.
- **Error relativo:** $e_r = \frac{0.5100}{82.4000} = 0.0062\text{ (o } 0.6189\%\text{)}$.

**Comparación y análisis crítico:** En **magnitud**, el error estimado ($0.5000\text{ mm}$) predice con alta precisión la magnitud del error real ($0.5100\text{ mm}$), con una diferencia de solo $0.0100\text{ mm}$. Sin embargo, en **signo son opuestos**: el estimador predijo $+0.5000\text{ mm}$ (subestimación), mientras que el valor real quedó $-0.5100\text{ mm}$ por debajo del polinomio (sobreestimación). Esto ocurre porque la fórmula teórica del resto $E(t) = \frac{f^{(6)}(\xi)}{6!}\prod (t - x_i)$ exige que $P(t) \in C^6$, hipótesis que no se cumple en registros pluviométricos reales: la lluvia frontal presenta pulsos convectivos discontinuos en sus derivadas superiores y discretización instrumental a $0.1\text{ mm}$, por lo que las derivadas de alto orden oscilan abruptamente.

---

## Pregunta 2: ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

### 2.1 Sistema de Vandermonde $4 \times 4$ en $S = \{0, 1, 2, 3\}$
Para $P_3(t) = a_3 t^3 + a_2 t^2 + a_1 t + a_0$ con los datos $Q(0) = 1072.99$, $Q(1) = 3442.50$, $Q(2) = 5481.77$ y $Q(3) = 5210.95$:
$$\begin{pmatrix} 0 & 0 & 0 & 1 \\ 1 & 1 & 1 & 1 \\ 8 & 4 & 2 & 1 \\ 27 & 9 & 3 & 1 \end{pmatrix} \begin{pmatrix} a_3 \\ a_2 \\ a_1 \\ a_0 \end{pmatrix} = \begin{pmatrix} 1072.9900 \\ 3442.5000 \\ 5481.7700 \\ 5210.9500 \end{pmatrix} \implies \begin{pmatrix} a_3 \\ a_2 \\ a_1 \\ a_0 \end{pmatrix} = \begin{pmatrix} -329.9750 \\ 824.8050 \\ 1874.6800 \\ 1072.9900 \end{pmatrix}$$

Polinomio resultante: $P_3(t) = -329.9750t^3 + 824.8050t^2 + 1874.6800t + 1072.9900\text{ m}^3/\text{s}$.

**Interpretación:** El coeficiente cúbico negativo ($a_3 = -329.9750$) refleja la rápida desaceleración y posterior descenso del hidrograma tras alcanzar la crecida máxima.

### 2.2 Polinomio en forma de Lagrange y verificación en $t = 2.5$
$$P_3(t) = \sum_{i=0}^{3} Q(t_i) L_i(t), \quad L_i(t) = \prod_{\substack{j=0 \\ j \neq i}}^{3} \frac{t - t_j}{t_i - t_j}$$

Evaluando los polinomios base en $t = 2.5\text{ días}$:
- $L_0(2.5) = \frac{(1.5)(0.5)(-0.5)}{-6} = 0.0625$; $L_1(2.5) = \frac{(2.5)(0.5)(-0.5)}{2} = -0.3125$
- $L_2(2.5) = \frac{(2.5)(1.5)(-0.5)}{-2} = 0.9375$; $L_3(2.5) = \frac{(2.5)(1.5)(0.5)}{6} = 0.3125$
- $P_3(2.5) = 0.0625(1072.99) - 0.3125(3442.50) + 0.9375(5481.77) + 0.3125(5210.95) = 5758.8619\text{ m}^3/\text{s}$.
- Con Vandermonde: $P_3(2.5) = -329.9750(2.5)^3 + 824.8050(2.5)^2 + 1874.6800(2.5) + 1072.9900 = 5758.8619\text{ m}^3/\text{s}$.

**Interpretación:** Ambos métodos coinciden exactamente hasta la cuarta cifra decimal ($5758.8619\text{ m}^3/\text{s}$), confirmando la equivalencia algebraica entre las representaciones de Vandermonde y Lagrange.

### 2.3 Derivada $P_3'(t) = 0$, peak y fecha/hora
Derivando el polinomio cúbico:
$$P_3'(t) = -989.9250t^2 + 1649.6100t + 1874.6800 = 0$$

Resolviendo la ecuación cuadrática se obtienen dos raíces: $t_1 = 2.4419\text{ días}$ y $t_2 = -0.7755\text{ días}$.
- **Raíz elegida:** Se selecciona **$t^* = 2.4419\text{ días}$** porque pertenece al dominio físico de la crecida $[0, 3]\text{ días}$ y corresponde a un máximo local ($P_3''(2.4419) = -3185.0249 < 0$), mientras que $t_2 = -0.7755\text{ días}$ (21 de junio) cae fuera del temporal y es un mínimo local.
- **Caudal máximo:** $P_3(2.4419) = 5764.4557\text{ m}^3/\text{s}$.
- **Fecha y hora aproximada:** Dado que $t = 2$ corresponde al 24 de junio a las 00:00 h y $0.4419\text{ días} \times 24\text{ h/día} = 10.6061\text{ h} \approx 10\text{ h } 36\text{ min}$, el peak ocurrió el **24 de junio de 2023 a las 10:36 horas**.

**Interpretación:** El río Maule alcanzó un caudal instantáneo estimado de $5764.4557\text{ m}^3/\text{s}$ en la mañana del 24 de junio, superando en $282.6857\text{ m}^3/\text{s}$ el promedio diario de ese día ($5481.7700\text{ m}^3/\text{s}$).

### 2.4 Comparación con polinomio de grado 2 en $S = \{1, 2, 3\}$
Ajustando la parábola por $(1, 3442.50)$, $(2, 5481.77)$ y $(3, 5210.95)$:
$$P_2(t) = -1155.0450t^2 + 5504.4050t - 906.8600 \implies P_2'(t) = -2310.0900t + 5504.4050 = 0$$

- **Instante peak $P_2$:** $t_2^* = 2.3828\text{ días}$ (**24 de junio a las 09:11 horas**).
- **Caudal máximo $P_2$:** $P_2(2.3828) = 5650.8920\text{ m}^3/\text{s}$.
- **Comparación e interpolación/extrapolación:** El modelo cúbico $P_3$ estima un caudal máximo $113.5637\text{ m}^3/\text{s}$ superior al modelo cuadrático $P_2$ y lo desplaza $1\text{ h } 25\text{ min}$ más tarde, debido a que incorpora el fuerte impulso ascendente entre $t = 0$ y $t = 1$. **Ambos cálculos son interpolación**, ya que $t^* = 2.4419 \in [0, 3]$ y $t_2^* = 2.3828 \in [1, 3]$ están contenidos dentro de sus respectivos intervalos nodales.

---

## Pregunta 3: Tasas de variación (Diferenciación numérica)

### 3.1 Intensidad de lluvia $P'(t)$ con fórmula central de 3 puntos ($h = 3\text{ h}$)
Aplicando $P'(t) \approx \frac{P(t + h) - P(t - h)}{2h}$ con $2h = 6\text{ h}$:

| $t$ [h] | $P(t-3)$ [mm] | $P(t+3)$ [mm] | $P'(t)$ [mm/h] |
| :---: | :---: | :---: | :---: |
| 6 | 1.4000 | 23.6000 | **3.7000** |
| 18 | 36.7000 | 53.0000 | **2.7167** |
| 30 | 55.8000 | 70.7000 | **2.4833** |
| 54 | 90.6000 | 102.2000 | **1.9333** |
| 78 | 122.7000 | 149.7000 | **4.5000** |

**Interpretación:** La lluvia fue más intensa en **$t = 78\text{ h}$** (25 de junio a las 06:00 horas), alcanzando una tasa media centrada de $4.5000\text{ mm/h}$.

### 3.2 Cálculo de $P'(78)$ con $h = 1\text{ h}$
Usando $P(77) = 141.5\text{ mm}$ y $P(79) = 148.7\text{ mm}$ con $h = 1\text{ h}$:
$$P'(78) = \frac{148.7000 - 141.5000}{2(1)} = 3.6000\text{ mm/h}$$

**Comparación:** Con $h = 1\text{ h}$ se obtiene $3.6000\text{ mm/h}$, un $20\%$ menor que con $h = 3\text{ h}$ ($4.5000\text{ mm/h}$). Representa mejor la intensidad a las 06:00 del 25 de junio el cálculo con **$h = 1\text{ h}$**, porque el error de truncamiento de la fórmula central es $O(h^2)$ (9 veces menor al reducir $h$ a un tercio) y evita promediar el aguacero intenso ocurrido previamente entre las 03:00 y 05:00 h ($141.5 - 122.7 = 18.8\text{ mm}$ en 2 horas).

### 3.3 Mayor intensidad del inciso 1 en $\text{m}^3/\text{h}$ sobre toda la comuna de Talca
Convirtiendo $i_{\max} = 4.5000\text{ mm/h} = 0.0045\text{ m/h}$ y multiplicando por la superficie comunal $A = 232\text{ km}^2 = 232,000,000\text{ m}^2$:
$$Q_{\text{lluvia}} = 0.0045\text{ m/h} \times 232,000,000\text{ m}^2 = 1,044,000.0000\text{ m}^3/\text{h}$$

**Interpretación:** Durante el pulso máximo del temporal, sobre la comuna de Talca precipitaban $1,044,000.0000\text{ m}^3$ ($1.0440\text{ Mm}^3$) de agua cada hora.

### 3.4 Tasa de variación del caudal $Q'(t)$ con $h = 1\text{ día}$
Aplicando $Q'(t) \approx \frac{Q(t + 1) - Q(t - 1)}{2(1)}$:

| $t$ [días] | Fecha | $Q(t-1)$ [$\text{m}^3/\text{s}$] | $Q(t+1)$ [$\text{m}^3/\text{s}$] | $Q'(t)$ [$(\text{m}^3/\text{s})/\text{día}$] |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 23 jun | 1072.9900 | 5481.7700 | **2204.3900** |
| 2 | 24 jun | 3442.5000 | 5210.9500 | **884.2250** |
| 3 | 25 jun | 5481.7700 | 3530.8300 | **-975.4700** |
| 4 | 26 jun | 5210.9500 | 2414.4600 | **-1398.2450** |
| 5 | 27 jun | 3530.8300 | 1980.5300 | **-775.1500** |
| 6 | 28 jun | 2414.4600 | 1658.5900 | **-377.9350** |
| 7 | 29 jun | 1980.5300 | 1457.8100 | **-261.3600** |

**Interpretación:** El río subió más rápido en **$t = 1$ (23 de junio)** a razón de $+2204.3900\text{ (m}^3/\text{s})/\text{día}$ y bajó más rápido en **$t = 4$ (26 de junio)** a razón de $-1398.2450\text{ (m}^3/\text{s})/\text{día}$. El cambio de signo de $Q'(t)$ ocurre **entre $t = 2$ (24 jun, $+884.2250$) y $t = 3$ (25 jun, $-975.4700$)**, lo que garantiza por el teorema de Bolzano la existencia de un máximo local en $(2, 3)$, coherente con el peak $t^* = 2.4419\text{ días}$ calculado en la Pregunta 2.

---

## Pregunta 4: ¿Cuántos metros cúbicos evacuó el Maule? (Integración de Newton-Cotes)

Con paso $h = 1\text{ día} = 86,400\text{ s}$ entre $t = 0$ y $t = 12$ ($13$ nodos):

1. **Trapecio compuesto (12 tramos):**
   $$V_{\text{trap}} = \frac{86,400}{2}\left[Q_0 + 2\sum_{i=1}^{11}Q_i + Q_{12}\right] = 43,200 \times 61,394.7900 = 2,652,254,928.0000\text{ m}^3 = \mathbf{2652.2549\text{ Mm}^3}$$
2. **Simpson 1/3 compuesto (6 bloques de 2 tramos):**
   $$V_{S1/3} = \frac{86,400}{3}\left[Q_0 + 4\sum_{\text{imp}}Q_i + 2\sum_{\text{par}}Q_i + Q_{12}\right] = 28,800 \times 92,573.9300 = 2,666,129,184.0000\text{ m}^3 = \mathbf{2666.1292\text{ Mm}^3}$$
3. **Simpson 3/8 compuesto (4 bloques de 3 tramos):**
   $$V_{S3/8} = \frac{3(86,400)}{8}\left[Q_0 + 3(Q_1+Q_2+Q_4+Q_5+Q_7+Q_8+Q_{10}+Q_{11}) + 2(Q_3+Q_6+Q_9) + Q_{12}\right] = 32,400 \times 82,290.5800 = \mathbf{2666.2148\text{ Mm}^3}$$
4. **Newton-Cotes cerrada $n=4$ (3 bloques de 4 tramos):**
   $$V_{n=4} = \frac{2(86,400)}{45}\sum_{\text{bloques}}(7f_0 + 32f_1 + 12f_2 + 32f_3 + 7f_4) = 3,840 \times 692,698.7700 = \mathbf{2659.9633\text{ Mm}^3}$$
5. **Exceso respecto a caudal base y comparación con embalse Colbún:**
   - Volumen base sin temporal ($268.15\text{ m}^3/\text{s}$ durante $12\text{ días}$): $V_{\text{base}} = 268.15 \times 12 \times 86,400 = 278.0179\text{ Mm}^3$.
   - Exceso evacuado (usando Simpson 1/3): $V_{\text{exceso}} = 2666.1292 - 278.0179 = \mathbf{2388.1113\text{ Mm}^3}$.
   - Porcentaje respecto al embalse Colbún ($1544.0000\text{ Mm}^3$): $\frac{2388.1113}{1544.0000} \times 100\% = \mathbf{154.6704\%}$.

| Método de integración | Bloques $\times$ Tramos | Volumen total [$\text{Mm}^3$] |
| :--- | :---: | :---: |
| Regla del Trapecio | $12 \times 1$ | 2652.2549 |
| Regla de Simpson 1/3 | $6 \times 2$ | 2666.1292 |
| Regla de Simpson 3/8 | $4 \times 3$ | 2666.2148 |
| Newton-Cotes cerrada ($n=4$) | $3 \times 4$ | 2659.9633 |

**Interpretación:** Durante los 12 días analizados, el exceso de agua transportado por el río Maule a causa del temporal ($2388.1113\text{ Mm}^3$) superó en más de una vez y media ($154.6704\%$) la capacidad máxima de almacenamiento del embalse Colbún.

---

## Pregunta 5: Metros cúbicos llovidos sobre Talca y análisis crítico

### 5.1 Volumen total llovido en Talca en los 4 días
Con $P(96) = 155.8\text{ mm} = 0.1558\text{ m}$ y superficie $A = 232\text{ km}^2 = 232,000,000\text{ m}^2$:
$$V_{\text{Talca}} = 0.1558\text{ m} \times 232,000,000\text{ m}^2 = \mathbf{36,145,600.0000\text{ m}^3} \text{ (}36.1456\text{ Mm}^3\text{)}$$
$$N_{\text{piscinas}} = \frac{36,145,600.0000\text{ m}^3}{2500.0000\text{ m}^3} = \mathbf{14,458.2400\text{ piscinas olímpicas}}$$

**Interpretación:** En 96 horas cayeron sobre la comuna de Talca $36.1456\text{ Mm}^3$ de agua, equivalentes a llenar aproximadamente $14,458$ piscinas olímpicas.

### 5.2 Lluvia diaria el 23 y 24 de junio ($P(48)$ estimado vs real)
- **Con $P(48)_{\text{est}} = 82.9100\text{ mm}$:**
  - 23 de junio: $82.9100 - 54.6000 = \mathbf{28.3100\text{ mm}}$ | 24 de junio: $114.8000 - 82.9100 = \mathbf{31.8900\text{ mm}}$.
- **Con $P(48)_{\text{real}} = 82.4000\text{ mm}$:**
  - 23 de junio: $82.4000 - 54.6000 = \mathbf{27.8000\text{ mm}}$ | 24 de junio: $114.8000 - 82.4000 = \mathbf{32.4000\text{ mm}}$.
- **Cambio por día:** El 23 de junio disminuye en **$0.5100\text{ mm}$** y el 24 de junio aumenta en **$0.5100\text{ mm}$**, manteniéndose constante la suma acumulada de ambos días ($60.2000\text{ mm}$).

### 5.3 Relación con el Teorema Fundamental del Cálculo, P3 y P4
Dado que la intensidad de precipitación es la derivada temporal de la lluvia acumulada, $i(t) = P'(t)$, por el **Segundo Teorema Fundamental del Cálculo** se cumple que:
$$\int_{0}^{96} i(t)\,dt = \int_{0}^{96} P'(t)\,dt = P(96) - P(0)$$
Esto vincula conceptualmente la **Pregunta 3** (diferenciación numérica: obtener una tasa instantánea $P'(t)$ a partir de un registro acumulado) con la **Pregunta 4** (integración numérica: acumular una tasa de flujo instantánea $Q(t)$ mediante cuadraturas de Newton-Cotes para obtener el volumen total evacuado).

### 5.4 Volumen más confiable de la Pregunta 4 (análisis crítico)
Los resultados más confiables son **Simpson 1/3 ($2666.1292\text{ Mm}^3$)** y **Simpson 3/8 ($2666.2148\text{ Mm}^3$)**, que coinciden dentro de un margen de $0.003\%$. Aunque la regla de Newton-Cotes $n=4$ posee un orden de error teórico superior ($O(h^6)$ frente a $O(h^4)$ de Simpson), los polinomios de grado 4 son más propensos a oscilaciones ante cambios abruptos de curvatura como el pico entre $t=0$ y $t=4$, mientras que el Trapecio ($O(h^2)$) subestima la concavidad de la crecida. Además, al tratarse de **promedios diarios** (que ya suavizan las fluctuaciones horarias) y no de mediciones instantáneas, las aproximaciones parabólicas/cúbicas por tramos de Simpson capturan mejor el área bajo el hidrograma sin sobreajustar.

---

## Prompts utilizados

| $N^{\circ}$ | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
| :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | P1.1 - P1.4 | Google Gemini | "Implementa en Python desde cero la tabla de diferencias divididas de Newton y la evaluacion regresiva para nodos no equiespaciados {39, 42, 45, 51, 54} en t=48." | La estructura de la matriz de diferencias divididas y el bucle de evaluación regresiva en `src/p1_newton.py`. | Contrasté los valores de la tabla manualmente con calculadora y comprobé que $N_4(48) = 82.9100\text{ mm}$ coincide con la fórmula progresiva. |
| 2 | P2.1 - P2.4 | Google Gemini | "Escribe una funcion de eliminacion gaussiana con pivoteo parcial en Python puro para resolver un sistema de Vandermonde 4x4 y verifica el resultado con Lagrange." | La función `resolver_gauss` en `src/p2_vandermonde_lagrange.py` y la conversión de fracción de día a fecha/hora. | Evalué $P_3(t)$ en los 4 nodos originales recuperando exactamente los caudales de la Tabla 2, y verifiqué que $P_3(2.5) = 5758.8619\text{ m}^3/\text{s}$ en ambos métodos. |
| 3 | P3.1 - P4.5 | Google Gemini | "Genera funciones separadas en Python para la derivada central de 3 puntos y las cuadraturas compuestas de Trapecio, Simpson 1/3, Simpson 3/8 y Newton-Cotes cerrada n=4." | Las funciones de cuadratura por bloques en `src/p4_integracion.py` y el formato de impresión a 4 decimales. | Verifiqué la suma de pesos de cada bloque (ej. $7+32+12+32+7=90$ en Boole) y comprobé que Simpson 1/3 y 3/8 coinciden en las primeras 4 cifras significativas ($2666.13$ vs $2666.21\text{ Mm}^3$). |