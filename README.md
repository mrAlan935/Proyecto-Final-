[![Open in MATLAB Online](https://www.mathworks.com/images/responsive/global/open-in-matlab-online.svg)](https://matlab.mathworks.com/open/github/v1?repo=mrAlan935/Proyecto-Final-)
# Modelado y Control del Sistema Nervioso y Sensorial en Neuropatía Periférica

Repositorio académico de la asignatura **Modelado de Sistemas Fisiológicos**, correspondiente al programa de **Ingeniería Biomédica** del Tecnológico Nacional de México / Instituto Tecnológico de Tijuana. Esta práctica integra modelado matemático basado en teoría de cable, analogías eléctricas de sistemas fisiológicos, análisis temporal y de estabilidad en lazo abierto, diseño de un controlador PID con realización analógica, simulación computacional en MATLAB/Simulink y reproducción independiente en Python.

El caso de estudio representa la **propagación y atenuación pasiva de una señal eléctrica a lo largo de una vía axonal periférica** mediante un circuito eléctrico de tercer orden ($R_1, L, C_1, R_2, R_3, C_2$). Se contrasta la respuesta de voltaje distal $V_s(t)$ ante un pulso de excitación $V_e(t)$ en un escenario fisiológico sano (**Control**), en una condición de **neuropatía periférica** (**Caso**) y bajo la acción de un **controlador PID en lazo cerrado** (`PID(t)`).

**Docente:** Dr. Paul Antonio Valle Trujillo

**Correo:** paul.valle@tectijuana.edu.mx

**Departamento:** Ingeniería Eléctrica y Electrónica

**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana

**Asignatura:** Modelado de Sistemas Fisiológicos

**Programa:** Ingeniería Biomédica

**Estudiantes:** Arredondo Medina Zaid Alexander · 23212180 · l23212180@tectijuana.edu.mx,Garcia Grijalva Armando · 23212195 · 23212195@tectijuana.edu.mx,Obregon Maldonado Alan Yahir · 23212221 · 23212221@tectijuana.edu.mx

**Repositorio de la asignatura:** https://github.com/DrPaulValle/MSF-IBF1020

**Sede:** Blvd. Alberto Limón Padilla s/n, Tijuana, C. P. 22454, B. C., México.

---

<a id="contenido"></a>
## Contenido

1. [Resumen](#resumen)
2. [Competencia y objetivos](#objetivos)
3. [Sistema fisiológico y enfermedad](#fisiologia)
4. [Analogía entre el circuito eléctrico y el sistema fisiológico](#analogia)
5. [Justificación de los parámetros del control y del caso](#parametros)
6. [Modelo matemático y función de transferencia](#modelo)
7. [Análisis temporal y de estabilidad en lazo abierto](#analisis)
8. [Selección y justificación de la señal de entrada](#senales)
9. [Control en lazo cerrado y sintonización PID](#pid)
10. [Implementación en MATLAB/Simulink y Python](#implementacion)
11. [Visualización de esquema fisiológico y gráficas](#visualizacion)
12. [Interpretación del comportamiento de la salida](#resultados)
13. [Flujo de trabajo](#flujo)
14. [Limitaciones del modelo propuesto](#limitaciones)
15. [Estructura del repositorio](#estructura)
16. [Requisitos](#requisitos)
17. [Conclusiones](#conclusiones)
18. [Referencias bibliográficas](#referencias)

---

<a id="resumen"></a>
## Resumen

La práctica tiene como propósito **modelar, analizar, simular y controlar** cualitativamente el comportamiento electrofisiológico pasivo del **sistema nervioso periférico (SNP)** en condiciones fisiológicas normales (**Control**) y ante **neuropatía periférica** (**Caso**) mediante un circuito eléctrico implementado en MATLAB/Simulink (`SistemaProyecto.slx` y `Proyecto_Final.mlx`) y verificado en Python (`nerviosoYsensorial_Python.py`).

A partir de las leyes de Kirchhoff y los fundamentos biofísicos de la teoría de cable, se deduce la representación integro-diferencial y la función de transferencia de tercer orden del circuito. Se evalúa el error en estado estacionario y la estabilidad en lazo abierto mediante el cálculo de polos por el método de Newton-Raphson y división sintética (`Proyecto final.pdf`). Posteriormente, se diseña un **controlador PID con retroalimentación negativa** que permite que la respuesta del sistema patológico (**Caso**) recupere la dinámica de referencia del sistema sano (**Control**), determinando los valores equivalentes de componentes pasivos ($R_e$, $R_r$, $C_e$, $C_r$).

**Palabras clave:** neuropatía periférica; sistema nervioso periférico; teoría de cable; conducción saltatoria; desmielinización; degeneración axonal; controlador PID; modelado de sistemas fisiológicos; MATLAB; Simulink; Python.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## Competencia y objetivos

### Competencia a desarrollar

Comprender los principios del modelado matemático de sistemas fisiológicos, las analogías eléctricas, el análisis de estabilidad mediante polos y el diseño de controladores PID en lazo cerrado, contrastando simulaciones en MATLAB/Simulink y Python aplicadas a una vía axonal periférica.

### Objetivo general

Formular, simular y controlar un modelo circuital de tercer orden del sistema nervioso periférico bajo condiciones de normalidad (**Control**) y neuropatía periférica (**Caso**), verificando analítica y computacionalmente la respuesta temporal de salida $V_s(t)$ en lazo abierto y cerrado.

### Objetivos específicos

- Describir la fisiología de la conducción saltatoria en el SNP y los mecanismos fisiopatológicos de la neuropatía periférica (desmielinización segmentaria y degeneración axonal).
- Establecer y justificar la analogía biofísica entre cada componente del circuito ($V_e(t)$, $R_1$, $L$, $C_1$, $R_2$, $R_3$, $C_2$ y $V_s(t)$ ) y las estructuras nerviosas periféricas.
- Deducir las ecuaciones integro-diferenciales y la función de transferencia de tercer orden $G(s) = V_s(s)/V_e(s)$ mediante análisis nodal en el dominio de Laplace.
- Calcular el error en estado estacionario y las raíces características (polos) de la planta en lazo abierto para ambos escenarios mediante Newton-Raphson y división sintética.
- Implementar y comparar las simulaciones de **Control**, **Caso** y **Tratamiento PID** en MATLAB/Simulink y Python ante un pulso rectangular de $1\,\mathrm{s}$ a $2\,\mathrm{s}$.
- Identificar críticamente las limitaciones inherentes a un modelo lineal, pasivo y de parámetros concentrados frente a la neurofisiología real.

[Volver al contenido](#contenido)

---

<a id="fisiologia"></a>
## Sistema fisiológico y enfermedad

### Fisiología del sistema nervioso periférico (SNP)

El **sistema nervioso periférico (SNP)** conecta el sistema nervioso central (SNC) con los receptores sensoriales, los músculos esqueléticos y los órganos efectores mediante nervios craneales y espinales. En condiciones fisiológicas normales, las fibras nerviosas periféricas mantienen un potencial de membrana en reposo (aproximadamente $-70\,\mathrm{mV}$ a $-90\,\mathrm{mV}$) gracias a los gradientes electroquímicos sostenidos por la bomba $\text{Na}^+/\text{K}^+$-ATPasa y la permeabilidad selectiva de los canales iónicos.

En las fibras motoras y sensitivas mielinizadas del SNP, las células de Schwann forman segmentos internodales de mielina de alta resistencia transversal y baja capacitancia, separados por los nodos de Ranvier (ricos en canales de $\text{Na}^+$ dependientes de voltaje). Esta arquitectura habilita la **conducción saltatoria**, asegurando una propagación rápida, sincronizada y energéticamente eficiente del potencial de acción.

### Fisiopatología de la neuropatía periférica

La **neuropatía periférica** comprende un grupo de trastornos estructurales y funcionales de los nervios periféricos (de etiología metabólica como la neuropatía diabética, tóxica, inflamatoria/inmunomediada o compresiva). Fisiopatológicamente se manifiesta mediante dos mecanismos principales, frecuentemente coexistentes:

1. **Desmielinización segmentaria:** daño de las células de Schwann o de la vaina de mielina, con ensanchamiento nodal y exposición de canales de $\text{K}^+$ yuxtanodales. Esto incrementa la capacitancia de membrana efectiva y la fuga de corriente transversal, provocando marcado enlentecimiento de la velocidad de conducción, dispersión temporal y bloqueo de conducción.
2. **Degeneración axonal:** pérdida de axones funcionales y reducción del calibre efectivo, lo que incrementa la resistencia longitudinal efectiva del haz nervioso y disminuye la amplitud del potencial de acción compuesto.

En términos biofísicos de la **teoría de cable**:

- Las **propiedades resistivas** corresponden tanto a la resistencia axial (longitudinal) del axoplasma y del fascículo nervioso como a la resistencia transversal de membrana/mielina frente a corrientes de fuga.
- Las **propiedades capacitivas** corresponden al almacenamiento de carga eléctrica en la bicapa lipídica y en las capas concéntricas de mielina de las células de Schwann.
- Las **propiedades inductivas** carecen de contraparte magnética real en el nervio periférico pasivo, empleándose únicamente como aproximación fenomenológica de orden dinámico o de cinética retardada de conductancias.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## Analogía entre el circuito eléctrico y el sistema fisiológico

La topología implementada en `SistemaProyecto.slx` consta de una fuente de tensión controlada por $V_e(t)$ en serie con $R_1$ y $L$, conectada a un primer nodo de potencial $V_1(t)$ con capacitancia en derivación $C_1$ a tierra; continúa una resistencia serie $R_2$ hacia un segundo nodo con resistencia en derivación $R_3$ y capacitancia en derivación $C_2$ a tierra. La salida $V_s(t)$ registra la tensión sobre $C_2$ respecto a tierra.

> **Observación técnica sobre el diagrama:** En la imagen de referencia del circuito aparece anotado `L = 1 uHertz`. Dado que los hertzios ($\mathrm{Hz}$) miden frecuencia y no inductancia, en el contexto de un inductor $L$ dicha anotación se interpreta como un error tipográfico de unidad por **microhenrios** ($\mu\mathrm{H}$). Asimismo, en el esquema ilustrativo [`Biorender.png`](Biorender.png) la resistencia serie $R_2$ aparece etiquetada visualmente como `R1: Sinápsis`.

| Componente eléctrico | Función dentro del circuito | Propiedad o proceso fisiológico representado | Justificación de la analogía |
| :--- | :--- | :--- | :--- |
| Fuente controlada $V_e(t)$ | Impone una señal de excitación o perturbación de voltaje en la entrada del circuito. | Estímulo eléctrico aferente/eferente o despolarización inicial (receptor sensorial). | Modela la excitación externa que inicia la propagación; es una **aproximación fenomenológica/didáctica**, no una fuente electroquímica iónica. |
| $R_1$ | Resistencia serie inicial entre la fuente de entrada y el primer nodo capacitivo. | Resistencia axial proximal del axoplasma/fascículo nervioso o impedancia de acoplamiento. | En teoría de cable, la resistencia serie limita la corriente longitudinal; su asignación a un tramo proximal es **biofísica simplificada/agrupada**. |
| $L$ | Elemento inductivo serie (anotado como `1 uHertz`, interpretable como $1\,\mu\mathrm{H}$). | Sin correspondencia anatómica o biofísica directa en el axón; aproximación de inercia dinámica. | Los nervios periféricos no poseen inductancia magnética relevante; su presencia es una **aproximación fenomenológica/didáctica** que eleva el orden del sistema. |
| $C_1$ | Capacitancia en derivación (a tierra) en el primer nodo. | Capacitancia de membrana (bicapa lipídica) y vaina de mielina del segmento proximal. | La bicapa lipídica y las envolturas de mielina actúan como dieléctrico entre medios conductores; es una **analogía biofísica cualitativa**. |
| $R_2$ | Resistencia serie de acoplamiento entre el primer y el segundo nodo. | Resistencia longitudinal internodal del axoplasma a lo largo del trayecto periférico. | Representa la oposición al flujo de corriente axial entre segmentos contiguos del nervio; es una **analogía biofísica fundamentada** (teoría de cable). |
| $R_3$ | Resistencia en derivación (a tierra) en el nodo de salida. | Resistencia transversal de aislamiento de la mielina y membrana (inversa de la conductancia de fuga). | En paralelo a tierra modela el aislamiento mielínico frente al espacio extracelular ($g_{\text{fuga}} = 1/R_3$); **analogía biofísica fundamentada**. |
| $C_2$ | Capacitancia en derivación (a tierra) en el nodo de salida, donde se mide $V_s(t)$. | Capacitancia de membrana en el segmento distal o sitio de registro nervioso. | Almacena carga localmente y gobierna la velocidad de despolarización en el extremo distal; **analogía biofísica agrupada**. |

[Volver al contenido](#contenido)

---

<a id="parametros"></a>
## Justificación de los parámetros del control y del caso

Los parámetros numéricos indicados son **heurísticos** (seleccionados para producir comportamientos dinámicos claramente diferenciables en simulación, sin representar mediciones experimentales directas ni validación clínica). Manteniendo inalterada la topología del circuito, las variaciones entre **Control** (nervio sano) y **Caso** (neuropatía periférica) son:

| Parámetro | Control (Sano) | Caso (Neuropatía) | Variación relativa |
| :--- | :---: | :---: | :--- |
| $L$ (interpretada) | $1\,\mu\mathrm{H}$ | $1\,\mu\mathrm{H}$ | Sin cambio ($1\times$) |
| $R_1$ | $8\,\mathrm{k}\Omega$ | $24\,\mathrm{k}\Omega$ | Incremento ($3\times$) |
| $R_2$ | $6\,\mathrm{k}\Omega$ | $30\,\mathrm{k}\Omega$ | Incremento ($5\times$) |
| $R_3$ | $150\,\mathrm{k}\Omega$ | $22\,\mathrm{k}\Omega$ | Disminución ($\approx 0.147\times$) |
| $C_1$ | $2\,\mu\mathrm{F}$ | $68\,\mu\mathrm{F}$ | Incremento ($34\times$) |
| $C_2$ | $1\,\mu\mathrm{F}$ | $10\,\mu\mathrm{F}$ | Incremento ($10\times$) |

### Efecto eléctrico y relación con la neuropatía periférica

- **Incremento de resistencias longitudinales ($R_1$ y $R_2$):** eleva la caída de potencial axial a lo largo de la vía y alarga las constantes de tiempo de carga, lo cual es fisiopatológicamente coherente con la **degeneración axonal** y la reducción del diámetro efectivo de las fibras (a menor área transversal axonal, mayor resistencia longitudinal $R_a$).
- **Aumento de capacitancias ($C_1$ y $C_2$) y caída de resistencia transversal ($R_3$):** refleja la **desmielinización segmentaria**. Al perderse capas aislantes de mielina de las células de Schwann, aumenta drásticamente la capacitancia de la membrana expuesta ($C_m$) y disminuye la resistencia transversal de membrana ($R_m$), incrementando las corrientes de fuga hacia el medio extracelular.

### Ganancia en estado estacionario

Ante una excitación sostenida, el divisor resistivo en estado estacionario viene dado por:

$$
\frac{V_s(\infty)}{V_e(\infty)} = \frac{R_3}{R_1 + R_2 + R_3}
$$

- **Control (Sano):** $\frac{150}{8 + 6 + 150} = \frac{150}{164} \approx 0.9146$
- **Caso (Neuropatía):** $\frac{22}{24 + 30 + 22} = \frac{22}{76} \approx 0.2895$

[Volver al contenido](#contenido)

---

<a id="modelo"></a>
## Modelo matemático y función de transferencia

El desarrollo analítico completo se documenta en [`Proyecto final.pdf`](Proyecto%20final.pdf). Definiendo $V_1(t)$ como el potencial en el primer nodo (entre $L$, $C_1$ y $R_2$) y $V_s(t)$ como el potencial en el nodo de salida (sobre $R_3$ y $C_2$), se plantean las ecuaciones circuitales.

### 1. Ecuaciones integro-diferenciales en el dominio del tiempo

Aplicando la Ley de Voltajes de Kirchhoff en la malla de entrada y las Leyes de Corrientes de Kirchhoff en los nodos $V_1(t)$ y $V_s(t)$:

$$
\begin{aligned}
V_e(t) - V_1(t) &= R_1 i_L(t) + L \frac{di_L(t)}{dt} \implies i_L(t) = \frac{1}{L} \int \left[ V_e(t) - V_1(t) - R_1 i_L(t) \right] dt \\
i_L(t) &= i_{C1}(t) + i_{R2}(t), \qquad i_{C1}(t) = C_1 \frac{dV_1(t)}{dt} \\
V_1(t) &= \frac{1}{C_1} \int \left[ i_L(t) - i_{R2}(t) \right] dt \\
i_{R2}(t) &= \frac{V_1(t) - V_s(t)}{R_2} = i_{R3}(t) + i_{C2}(t) \\
i_{R3}(t) &= \frac{V_s(t)}{R_3}, \qquad i_{C2}(t) = C_2 \frac{dV_s(t)}{dt} \\
V_s(t) &= \frac{1}{C_2} \int \left[ i_{R2}(t) - i_{R3}(t) \right] dt
\end{aligned}
$$

### 2. Deducción de la función de transferencia en el dominio de Laplace

Con condiciones iniciales nulas, aplicando la transformada de Laplace al nodo de salida $V_s(s)$:

$$
\frac{V_1(s) - V_s(s)}{R_2} = \frac{V_s(s)}{R_3} + C_2 s V_s(s) = V_s(s) \left( \frac{1 + R_3 C_2 s}{R_3} \right)
$$

Despejando el potencial intermedio $V_1(s)$ en función de $V_s(s)$ (Ecuación 1):

$$
V_1(s) = V_s(s) \left[ \frac{R_3 + R_2 + R_2 R_3 C_2 s}{R_3} \right]
$$

Sustituyendo $i_L(s) = C_1 s V_1(s) + \frac{V_1(s) - V_s(s)}{R_2}$ y $V_1(s)$ en la ecuación de la malla de entrada $V_e(s) = V_1(s) + (R_1 + Ls)i_L(s)$:

$$
V_e(s) = V_s(s) \left\lbrace \frac{R_3 + R_2 + R_2 R_3 C_2 s}{R_3} + (R_1 + Ls) \left[ \frac{C_1 s (R_3 + R_2 + R_2 R_3 C_2 s) + (1 + R_3 C_2 s)}{R_3} \right] \right\rbrace
$$

Agrupando términos por potencias de $s$, se obtiene la **función de transferencia de tercer orden** (debido a los tres elementos independientes de almacenamiento de energía: $L$, $C_1$ y $C_2$):

$$
G(s) = \frac{V_s(s)}{V_e(s)} = \frac{R_3}{a_3 s^3 + a_2 s^2 + a_1 s + a_0}
$$

donde los coeficientes del denominador están dados por:

$$
\begin{aligned}
a_3 &= L R_2 R_3 C_1 C_2 \\
a_2 &= R_1 R_2 R_3 C_1 C_2 + L \left[ (R_2 + R_3) C_1 + R_3 C_2 \right] \\
a_1 &= R_1 \left[ (R_2 + R_3) C_1 + R_3 C_2 \right] + L + R_2 R_3 C_2 \\
a_0 &= R_1 + R_2 + R_3
\end{aligned}
$$

### 3. Funciones de transferencia numéricas

Sustituyendo los valores de **Control** y **Caso**:

- **Planta Control (Sano):**

$$
G_{\text{Control}}(s) = \frac{1.5 \times 10^5}{1.8 \times 10^{-9} s^3 + 14.4 s^2 + 4596 s + 1.64 \times 10^5}
$$

- **Planta Caso (Neuropatía Periférica):**

$$
G_{\text{Caso}}(s) = \frac{2.2 \times 10^4}{4.488 \times 10^{-7} s^3 + 10771.2 s^2 + 96744 s + 7.6 \times 10^4}
$$

[Volver al contenido](#contenido)

---

<a id="analisis"></a>
## Análisis temporal y de estabilidad en lazo abierto

### 1. Error en estado estacionario ante escalón unitario

Para una entrada escalón unitario $V_e(s) = \frac{1}{s}$, aplicando el teorema del valor final:

$$
e_{ss} = \lim_{s \to 0} s \cdot V_e(s) \left[ 1 - G(s) \right] = 1 - \frac{R_3}{R_1 + R_2 + R_3}
$$

- **Error en Control (Sano):**

$$
e_{ss,\text{Control}} = 1 - \frac{150\,\mathrm{k}\Omega}{8\,\mathrm{k}\Omega + 6\,\mathrm{k}\Omega + 150\,\mathrm{k}\Omega} = 1 - 0.9146 \approx 0.0854\,\mathrm{V} \quad (\approx 0.08\,\mathrm{V})
$$

- **Error en Caso (Neuropatía):**

$$
e_{ss,\text{Caso}} = 1 - \frac{22\,\mathrm{k}\Omega}{24\,\mathrm{k}\Omega + 30\,\mathrm{k}\Omega + 22\,\mathrm{k}\Omega} = 1 - 0.2895 \approx 0.7105\,\mathrm{V} \quad (\approx 0.71\,\mathrm{V})
$$

### 2. Cálculo de polos y estabilidad mediante Newton-Raphson y división sintética

Las raíces de la ecuación característica $a_3 \lambda^3 + a_2 \lambda^2 + a_1 \lambda + a_0 = 0$ determinan la estabilidad del sistema en lazo abierto. Normalizando el polinomio al dividir entre $a_3$:

$$
P(\lambda) = \lambda^3 + c_2 \lambda^2 + c_1 \lambda + c_0 = 0
$$

Para hallar el polo rápido $\lambda_1$, se toma como aproximación inicial $\lambda^{(0)} = -c_2$ y se aplica una iteración del método de **Newton-Raphson**:

$$
\lambda^{(k+1)} = \lambda^{(k)} - \frac{P(\lambda^{(k)})}{P'(\lambda^{(k)})}
$$

Posteriormente, mediante **división sintética** $P(\lambda) = (\lambda - \lambda_1)(A\lambda^2 + B\lambda + C)$ con $A = 1$, $B = c_2 + \lambda_1$ y $C = c_1 + B\lambda_1$, se obtienen los dos polos dominantes $\lambda_{2,3}$ mediante la fórmula cuadrática.

#### Escenario Control (Sano)

Polinomio normalizado ($a_3 = 1.8 \times 10^{-9}$):

$$
P_{\text{Control}}(\lambda) = \lambda^3 + (8 \times 10^9)\lambda^2 + (2.5533 \times 10^{12})\lambda + (9.1111 \times 10^{13}) = 0
$$

1. **Polo rápido** ($\lambda_1$): partiendo de $\lambda^{(0)} = -8 \times 10^9$, con $P(-8\times 10^9) = -2.0426 \times 10^{22}$ y $P'(-8\times 10^9) = 6.4000 \times 10^{19}$, se obtiene:

$$
\lambda_1 = -8 \times 10^9 - \frac{-2.0426 \times 10^{22}}{6.4000 \times 10^{19}} = -7\,999\,999\,681\,\mathrm{s}^{-1}
$$

2. **Polos dominantes** ($\lambda_2, \lambda_3$): reduciendo a $\lambda^2 + 319.1667\lambda + 11\,388.8889 = 0$:

$$
\lambda_2 = -40.9328\,\mathrm{s}^{-1}, \qquad \lambda_3 = -278.2339\,\mathrm{s}^{-1}
$$

#### Escenario Caso (Neuropatía Periférica)

Polinomio normalizado ($a_3 = 4.488 \times 10^{-7}$):

$$
P_{\text{Caso}}(\lambda) = \lambda^3 + (2.4 \times 10^{10})\lambda^2 + (2.155615 \times 10^{11})\lambda + (1.693405 \times 10^{11}) = 0
$$

1. **Polo rápido** ($\lambda_1$): partiendo de $\lambda^{(0)} = -2.4 \times 10^{10}$, con $P(-2.4\times 10^{10}) = -5.1735 \times 10^{21}$ y $P'(-2.4\times 10^{10}) = 5.76 \times 10^{20}$, se obtiene:

$$
\lambda_1 = -2.4 \times 10^{10} - \frac{-5.1735 \times 10^{21}}{5.76 \times 10^{20}} = -23\,999\,999\,991\,\mathrm{s}^{-1}
$$

2. **Polos dominantes** ($\lambda_2, \lambda_3$): reduciendo a $\lambda^2 + 8.9817\lambda + 7.0559 = 0$:

$$
\lambda_2 = -0.8698\,\mathrm{s}^{-1}, \qquad \lambda_3 = -8.1119\,\mathrm{s}^{-1}
$$

| Escenario | Polo $\lambda_1$ (rápido) | Polo $\lambda_2$ (dominante lento) | Polo $\lambda_3$ (intermedio) | Estabilidad y régimen |
| :--- | :---: | :---: | :---: | :--- |
| **Control (Sano)** | $-8.00 \times 10^9\,\mathrm{s}^{-1}$ | $-40.93\,\mathrm{s}^{-1}$ | $-278.23\,\mathrm{s}^{-1}$ | **Estable** (todos $\text{Re}(\lambda_i) < 0$), sobreamortiguado rápido |
| **Caso (Neuropatía)** | $-2.40 \times 10^{10}\,\mathrm{s}^{-1}$ | $-0.87\,\mathrm{s}^{-1}$ | $-8.11\,\mathrm{s}^{-1}$ | **Estable** (todos $\text{Re}(\lambda_i) < 0$), sobreamortiguado lento |

> **Interpretación dinámica de los polos:** En el **Caso** patológico, el polo dominante se desplaza desde $-40.93\,\mathrm{s}^{-1}$ hasta $-0.87\,\mathrm{s}^{-1}$ ($\approx 47$ veces más cercano al origen), incrementando la constante de tiempo dominante de $\tau \approx 24.4\,\mathrm{ms}$ a $\tau \approx 1.15\,\mathrm{s}$, lo que explica matemáticamente el marcado enlentecimiento de la conducción y recuperación.

[Volver al contenido](#contenido)

---

<a id="senales"></a>
## Selección y justificación de la señal de entrada

### Comparativa de señales de prueba

| Señal de entrada | Ventajas | Limitaciones |
| :--- | :--- | :--- |
| **Escalón** | Permite medir directamente retardo, constante de tiempo, tiempo de establecimiento y atenuación estacionaria. | Representa una despolarización sostenida indefinida, poco representativa de impulsos nerviosos fásicos. |
| **Pulso rectangular finito** | Aproxima un estímulo nervioso acotado y permite evaluar tanto la fase de excitación/propagación como la recuperación basal. | La duración y amplitud son convencionales en modelos lineales; introduce transiciones abruptas. |
| **Señal sinusoidal** | Útil para caracterizar respuesta en frecuencia, atenuación espectral y desfase. | No reproduce la morfología temporal discreta de la conducción nerviosa periférica. |
| **Rampa** | Evalúa la respuesta ante estímulos graduales y el retardo de seguimiento. | Dificulta aislar visualmente las constantes de tiempo rápidas y el retorno al reposo. |
| **Señal pseudoaleatoria** | Excita múltiples frecuencias simultáneamente para identificación de sistemas. | Carece de interpretación intuitiva como estímulo electrofisiológico estándar en estudios de conducción. |

### Parámetros de la señal configurada en simulación

Tanto en Simulink (`SistemaProyecto.slx`) como en Python (`nerviosoYsensorial_Python.py`), se emplea un **pulso rectangular de duración finita** definido en una ventana de simulación de $0 \le t \le 10\,\mathrm{s}$ (con paso $\Delta t = 10^{-3}\,\mathrm{s}$):

$$
V_e(t) = A \left[ u(t - t_{\text{ini}}) - u(t - t_{\text{fin}}) \right]
$$

- **Amplitud:** $A = 1\,\mathrm{V}$ (valor normalizado académico; el circuito es lineal y carece de umbral de disparo).
- **Ventana del pulso:** inicio en $t_{\text{ini}} = 1\,\mathrm{s}$ y finalización en $t_{\text{fin}} = 2\,\mathrm{s}$ (duración $T_p = 1\,\mathrm{s}$).
- **Interpretación fisiológica:** representa un **estímulo eléctrico aplicado sobre un tronco nervioso periférico** (como en estudios de neuroconducción) que genera una onda de despolarización pasiva propagada hacia el segmento distal, seguida de una fase de repolarización/descarga a partir de $t = 2\,\mathrm{s}$.

> **Distinción entre escalas:** Los valores de amplitud ($1\,\mathrm{V}$) y duración ($1\,\mathrm{s}$) son **parámetros normalizados con fines académicos** para ajustar la escala temporal a los capacitores de microfaradios del modelo; en neurofisiología real, los potenciales de membrana son del orden de decenas de milivoltios y los estímulos duran fracciones de milisegundo ($0.1$–$1\,\mathrm{ms}$).

[Volver al contenido](#contenido)

---

<a id="pid"></a>
## Control en lazo cerrado y sintonización PID

Para compensar la pérdida de amplitud y el enlentecimiento temporal ocasionados por la neuropatía periférica (**Caso**), se implementa un **controlador PID con retroalimentación negativa unitaria** tomando como referencia la respuesta fisiológica sana (`Control`).

### 1. Ganancias sintonizadas y realización analógica

En `nerviosoYsensorial_Python.py` y `SistemaProyecto.slx`, las ganancias sintonizadas del controlador PID y los valores equivalentes de resistencias y capacitores (fijando $C_r = 1\,\mu\mathrm{F}$) son:

| Parámetro del controlador | Valor numérico | Relación analógica / Unidad |
| :--- | :---: | :--- |
| Ganancia proporcional ($k_P$) | $2\,933\,219.9748$ | $k_P = R_r / R_e$ |
| Ganancia integral ($k_I$) | $258\,535\,648.17$ | $k_I = 1 / (R_e C_r)$ |
| Ganancia derivativa ($k_D$) | $7\,394.1764$ | $k_D = C_e R_r$ |
| Capacitor de referencia ($C_r$) | $1 \times 10^{-6}$ | $\mathrm{F}$ ($1\,\mu\mathrm{F}$) |
| Resistencia de entrada ($R_e$) | $3.8679 \times 10^{-3}$ | $\Omega$ ($R_e = \frac{1}{C_r k_I}$) |
| Resistencia de retroalimentación ($R_r$) | $11\,345.5177$ | $\Omega$ ($R_r = k_P R_e$) |
| Capacitor derivativo ($C_e$) | $0.6517$ | $\mathrm{F}$ ($C_e = k_D / R_r$) |

### 2. Función de transferencia del controlador PID analógico

La función de transferencia utilizada en la implementación computacional corresponde a la forma racional del circuito PID con amplificadores operacionales:

$$
\text{PID}(s) = \frac{R_e R_r C_e C_r s^2 + (R_e C_e + R_r C_r) s + 1}{R_e C_r s}
$$

y el sistema en lazo cerrado operando sobre la planta patológica $G_{\text{Caso}}(s)$ se expresa como:

$$
T(s) = \frac{\text{PID}(s)\,G_{\text{Caso}}(s)}{1 + \text{PID}(s)\,G_{\text{Caso}}(s)}
$$

[Volver al contenido](#contenido)

---

<a id="implementacion"></a>
## Implementación en MATLAB/Simulink y Python

El proyecto cuenta con dos entornos computacionales independientes que reproducen exactamente las mismas ecuaciones, parámetros y señales:

1. **MATLAB y Simulink (`Proyecto_Final.mlx` y `SistemaProyecto.slx`):**
   - Implementa el circuito eléctrico mediante bloques físicos/matemáticos en Simulink, comparando simultáneamente la señal de entrada $V_e(t)$, la respuesta sana $V_s(t)\ \text{Control}$, la respuesta patológica $V_s(t)\ \text{Caso}$ y la salida controlada `PID(t)`.
   - Exporta los resultados gráficos al archivo [`Control y caso.matlab.pdf`](Control%20y%20caso.matlab.pdf).
2. **Python (`nerviosoYsensorial_Python.py`):**
   - Construye las funciones de transferencia de tercer orden mediante la biblioteca `python-control` (`ctrl.tf`), calcula el lazo cerrado con `ctrl.feedback(ctrl.series(PID, sysCaso), 1, sign=-1)` y simula la respuesta forzada mediante `ctrl.forced_response`.
   - Exporta la figura comparativa al archivo [`SeñalNervioso&Sensorial_Python.pdf`](SeñalNervioso%26Sensorial_Python.pdf).

### Fragmento principal de simulación en Python (`nerviosoYsensorial_Python.py`)

```python
def sis(R1, R2, R3, C1, C2, nombre):
    L = 1E-6
    a3 = L * R2 * R3 * C1 * C2
    a2 = R1 * R2 * R3 * C1 * C2 + L * ((R2 + R3) * C1 + R3 * C2)
    a1 = R1 * ((R2 + R3) * C1 + R3 * C2) + L + R2 * R3 * C2
    a0 = R1 + R2 + R3
    num = [R3]
    den = [a3, a2, a1, a0]
    return ctrl.tf(num, den)

sysControl = sis(8E3, 6E3, 150E3, 2E-6, 1E-6, "Control")
sysCaso    = sis(24E3, 30E3, 22E3, 68E-6, 10E-6, "Caso")
```

[Volver al contenido](#contenido)

---

<a id="visualizacion"></a>
## Visualización de esquema fisiológico y gráficas

### Esquema fisiopatológico en BioRender (`Biorender.png`)

![Esquema fisiológico de neuropatía periférica](Biorender.png)

### Resultados de simulación en MATLAB/Simulink y Python

Dado que GitHub no incrusta documentos `.pdf` directamente como imágenes dentro del Markdown, puedes abrir las gráficas vectoriales exportadas desde ambos entornos mediante los siguientes enlaces directos a los archivos del repositorio:

- **Simulación en MATLAB/Simulink:** [`Control y caso.matlab.pdf`](Control%20y%20caso.matlab.pdf)
- **Simulación en Python:** [`SeñalNervioso&Sensorial_Python.pdf`](SeñalNervioso%26Sensorial_Python.pdf)
- **Desarrollo matemático manuscrito:** [`Proyecto final.pdf`](Proyecto%20final.pdf)

#### Convención de señales en las gráficas

- $V_e(t)$: Pulso rectangular de excitación de amplitud $1\,\mathrm{V}$ aplicado entre $t = 1\,\mathrm{s}$ y $t = 2\,\mathrm{s}$.
- $V_s(t)$ **Control:** Respuesta del nervio sano en lazo abierto (alcanza una meseta estable de $\approx 0.915\,\mathrm{V}$ y retorna rápidamente a $0\,\mathrm{V}$ tras $t = 2\,\mathrm{s}$).
- $V_s(t)$ **Caso:** Respuesta con neuropatía periférica en lazo abierto (ascenso lento que alcanza apenas un pico de $\approx 0.156\,\mathrm{V}$ en $t = 2\,\mathrm{s}$ sin llegar a la meseta estacionaria, seguido de un decaimiento exponencial prolongado hasta $t \approx 7\,\mathrm{s}$).
- $\text{PID}(t)$: Respuesta del sistema patológico en lazo cerrado con el controlador PID sintonizado, superponiéndose fielmente sobre la trayectoria de referencia $V_s(t)$ **Control**.

[Volver al contenido](#contenido)

---

<a id="resultados"></a>
## Interpretación del comportamiento de la salida

Al contrastar las curvas simuladas de **Control**, **Caso** y **Tratamiento PID** en [`Control y caso.matlab.pdf`](Control%20y%20caso.matlab.pdf) y [`SeñalNervioso&Sensorial_Python.pdf`](SeñalNervioso%26Sensorial_Python.pdf):

| Característica de $V_s(t)$ | Comportamiento observado (Caso vs. Control) | Efecto del controlador `PID(t)` | Correlato clínico / electrofisiológico |
| :--- | :--- | :--- | :--- |
| **Amplitud pico** | Cae de $\approx 0.915\,\mathrm{V}$ (Control) a $\approx 0.156\,\mathrm{V}$ (Caso) durante el pulso de $1\,\mathrm{s}$. | Restaura la amplitud de meseta a $\approx 0.915\,\mathrm{V}$, igualando al Control. | Caída de amplitud del potencial de acción compuesto por pérdida axonal y bloqueo de conducción. |
| **Atenuación** | Mayor atenuación espacial/nodal por el aumento de $R_1 + R_2$ y fuga transversal por reducción de $R_3$. | Compensa las pérdidas resistivas mediante la acción proporcional e integral. | Pérdida de corriente electrotonal a través de segmentos internodales desmielinizados. |
| **Tiempo de respuesta y establecimiento** | En el Control alcanza la meseta en $\approx 0.2\,\mathrm{s}$; en el Caso no logra estabilizarse antes de finalizar el pulso. | Elimina el retardo excesivo y recupera el tiempo de subida del nervio sano. | Enlentecimiento de la velocidad de conducción nerviosa (VCN) y aumento de la latencia distal. |
| **Oscilaciones** | Sistema fuertemente sobreamortiguado en ambos escenarios ($L = 1\,\mu\mathrm{H}$ frente a $R \sim \mathrm{k}\Omega$ y $C \sim \mu\mathrm{F}$). | Transición suave sin sobreimpulso apreciable al seguir la referencia sana. | Ausencia de oscilaciones subamortiguadas en la conducción pasiva. |
| **Recuperación post-estímulo** | En el Control decae a $0\,\mathrm{V}$ en $\approx 0.2\,\mathrm{s}$ tras $t = 2\,\mathrm{s}$; en el Caso tarda más de $4\,\mathrm{s}$ en descargarse. | Acelera la descarga capacitiva siguiendo el flanco de bajada del Control. | Retención de carga y descarga lenta por el incremento de capacitancia de membrana ($C_1 = 68\,\mu\mathrm{F}$). |

[Volver al contenido](#contenido)

---

<a id="flujo"></a>
## Flujo de trabajo

```mermaid
flowchart TD
    A[Fisiologia del SNP y Neuropatia Periferica] --> B[Teoria de Cable y Analogia Electrica]
    B --> C[Topologia Circuital: R1, L, C1, R2, R3, C2]
    C --> D[Ecuaciones Integro-Diferenciales y Laplace]
    D --> E[Funcion de Transferencia de 3er Orden]
    E --> F[Polos por Newton-Raphson y Error Estacionario]
    C --> G[Parametros Heuristicos: Control vs. Caso]
    E --> H[Diseno de Controlador PID y Componentes Analogicos]
    G --> I[Simulacion en MATLAB / Simulink]
    H --> I
    G --> J[Simulacion en Python]
    H --> J
    I --> K[Verificacion Cruzada de Graficas y Resultados]
    J --> K
    K --> L[Reporte LaTeX y Documentacion en GitHub]
```

[Volver al contenido](#contenido)

---

<a id="limitaciones"></a>
## Limitaciones del modelo propuesto

Por tratarse de un **circuito lineal, pasivo y de parámetros concentrados**, el modelo presenta limitaciones fundamentales frente a la neurofisiología real:

1. **Ausencia de excitabilidad activa (no linealidad):** No incorpora canales iónicos dependientes de voltaje ($\text{Na}_v, \text{K}_v$) ni regeneración todo-o-nada del potencial de acción, por lo que la señal solo se atenúa pasivamente en lugar de regenerarse en los nodos de Ranvier.
2. **Discretización espacial limitada:** Dos nodos capacitivos ($C_1$ y $C_2$) condensan todo el nervio periférico en un sistema de parámetros agrupados, sin representar la secuencia periódica real de internodos mielinizados y nodos de Ranvier.
3. **Omisión de mecanismos fisiopatológicos complejos:** No modela el estrés oxidativo, la microangiopatía endoneural, el edema, la infiltración inflamatoria ni la remodelación de canales iónicos propios de las neuropatías periféricas.
4. **Inductancia sin base biofísica:** El inductor $L = 1\,\mu\mathrm{H}$ es un elemento puramente circuital sin equivalente anatómico en las fibras nerviosas periféricas.
5. **Realización física del controlador PID:** Las ganancias sintonizadas en simulación ($k_P \approx 2.93 \times 10^6$, $k_I \approx 2.59 \times 10^8$) arrojan valores extremos en los componentes analógicos calculados ($R_e \approx 3.87\,\mathrm{m}\Omega$ y $C_e \approx 0.65\,\mathrm{F}$), los cuales son ideales para simulación matemática pero requerirían escalamiento de impedancias o ganancias distribuidas para su montaje físico en protoboard.

> **Advertencia metodológica:** Obtener curvas distintas entre el **Control** y el **Caso** en simulación **no constituye validación experimental ni clínica** de la neuropatía periférica; únicamente demuestra que la variación heurística de parámetros pasivos altera la función de transferencia del circuito.

[Volver al contenido](#contenido)

---

<a id="estructura"></a>
## Estructura del repositorio

```text
.
├── README.md                                                                 # Documentación técnica y análisis completo del proyecto
├── modelado_circuital_del_sistema_nervioso_y_neuropat_a_perif_rica.tex      # Código fuente del reporte técnico en LaTeX
├── Proyecto final.pdf                                                        # Desarrollo matemático manuscrito (Laplace, polos y error)
├── Biorender.png                                                             # Esquema fisiológico de la vía sensorial y neuropatía periférica
├── SistemaProyecto.slx                                                       # Modelo circuital y lazo de control PID en Simulink
├── Proyecto_Final.mlx                                                        # Cuaderno ejecutable de MATLAB
├── Control y caso.matlab.pdf                                                 # Gráfica comparativa exportada desde MATLAB/Simulink
├── nerviosoYsensorial_Python.py                                              # Script de simulación y control en Python
└── SeñalNervioso&Sensorial_Python.pdf                                        # Gráfica comparativa exportada desde Python
```

[Volver al contenido](#contenido)

---

<a id="requisitos"></a>
## Requisitos

### Software

- **MATLAB** y **Simulink** (con **Control System Toolbox** y **Simscape Electrical**) para ejecutar `Proyecto_Final.mlx` y `SistemaProyecto.slx`.
- **Python 3** con las bibliotecas `numpy`, `matplotlib` y `control` (`python-control`) para ejecutar `nerviosoYsensorial_Python.py`.
- Compilador **LaTeX** compatible con `fontspec` y `babel` (**XeLaTeX** o **LuaLaTeX** con tipografía *Noto Sans*) para compilar `modelado_circuital_del_sistema_nervioso_y_neuropat_a_perif_rica.tex`.
- **Git y GitHub** para el control de versiones y entrega académica.

[Volver al contenido](#contenido)

---

<a id="conclusiones"></a>
## Conclusiones

El circuito implementado en MATLAB/Simulink y Python proporciona una **representación cualitativa y didáctica coherente** de los efectos electrofisiológicos pasivos de la neuropatía periférica. El incremento de las resistencias longitudinales ($R_1, R_2$) y de las capacitancias nodales ($C_1, C_2$), combinado con la disminución de la resistencia transversal de aislamiento ($R_3$), desplaza el polo dominante hacia el origen (de $-40.93\,\mathrm{s}^{-1}$ a $-0.87\,\mathrm{s}^{-1}$) y reproduce conceptualmente la atenuación de amplitud (caída de ganancia estacionaria de $0.915$ a $0.289$) y el enlentecimiento temporal característicos de la desmielinización y la pérdida axonal. Asimismo, la incorporación de un controlador PID en retroalimentación negativa demuestra matemáticamente cómo compensar la pérdida de ganancia y el retardo dinámico para restituir la respuesta de referencia sana.

[Volver al contenido](#contenido)

---

<a id="referencias"></a>
## Referencias bibliográficas

[1] J. E. Hall y M. E. Hall, *Guyton and Hall Textbook of Medical Physiology*, 14th ed., Elsevier, 2021.

[2] M. C. Kiernan, H. Bostock, S. B. Park, R. Kaji, C. Krarup, A. V. Krishnan, C. S.-Y. Lin, S. Misawa, M. Moldovan, J. Sung, S. Vucic, B. J. Wainger, S. Waxman y D. Burke, "Measurement of axonal excitability: Consensus guidelines," *Clinical Neurophysiology*, vol. 131, no. 1, pp. 308–323, 2020. https://doi.org/10.1016/j.clinph.2019.07.023

[3] W. Rall, "Core conductor theory and cable properties of neurons," en E. R. Kandel (Ed.), *Handbook of Physiology: The Nervous System*, vol. 1, pp. 39–97, American Physiological Society, 1977.

[4] Å. B. Vallbo, K.-E. Hagbarth y B. G. Wallin, "Microneurography: How the technique developed and its role in the investigation of the sympathetic nervous system," *Journal of Applied Physiology*, vol. 96, no. 4, pp. 1262–1269, 2004. https://doi.org/10.1152/japplphysiol.00470.2003

[5] P. A. Valle, *Syllabus para Modelado de Sistemas Fisiológicos*, Tecnológico Nacional de México / Instituto Tecnológico de Tijuana, Tijuana, B. C., México, 2026. Disponible en: https://biomath.xyz/course/
