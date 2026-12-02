import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from calculos import calcular_fuerzas, calcular_campo_en_punto

def fmt(valor, decimales=3):
    """Convierte un número flotante a notación científica LaTeX: a × 10^b"""
    if valor == 0:
        return f"0.{'0'*decimales}"
    texto = f"{valor:.{decimales}e}"  # Ej: '2.045e-02'
    mantisa, exponente = texto.split('e')
    exp_int = int(exponente)
    if exp_int == 0:
        return mantisa
    return f"{mantisa} \\times 10^{{{exp_int}}}"

st.set_page_config(page_title="Simulador Electrostático", layout="wide")
st.title("Simulador de Cargas Eléctricas, Fuerzas y Campo Eléctrico")
st.markdown("Unidades de entrada: **Cargas en microcoulombs ($\mu$C)** y **Posiciones en metros (m)**.")

# --- BARRA LATERAL: CONFIGURACIÓN ---
st.sidebar.header("1. Configuración del Sistema")
dimension = st.sidebar.radio("Dimensión del sistema:", ["1D (Eje X)", "2D (Plano XY)"])
es_2d = (dimension == "2D (Plano XY)")

min_cargas = 3 if es_2d else 2
num_cargas = st.sidebar.number_input("Número de cargas:", min_value=min_cargas, max_value=10, value=min_cargas)

st.sidebar.header("2. Datos de las Cargas")
cargas = []
posiciones_vistas = set()
error_posicion = False

for i in range(int(num_cargas)):
    st.sidebar.markdown(f"**Carga $q_{{{i+1}}}$**")
    col1, col2, col3 = st.sidebar.columns(3)
    q_uc = col1.number_input(f"q{i+1} (μC)", value=5.0 if i % 2 == 0 else -5.0, key=f"q_{i}")
    x = col2.number_input(f"x{i+1} (m)", value=float(i * 2.0), key=f"x_{i}")
    y = col3.number_input(f"y{i+1} (m)", value=float(i % 2) if es_2d else 0.0, disabled=not es_2d, key=f"y_{i}")
    
    # Validación: impedir dos cargas en la misma posición
    coord_tupla = (round(x, 6), round(y, 6))
    if coord_tupla in posiciones_vistas:
        error_posicion = True
    posiciones_vistas.add(coord_tupla)
    
    cargas.append({
        'q_uc': q_uc,
        'q': q_uc * 1e-6,  # Conversión a Coulombs
        'pos': np.array([x, y])
    })

st.sidebar.header("3. Carga Objetivo y Puntos de Campo")
indice_obj = st.sidebar.selectbox(
    "Calcular fuerza sobre:",
    options=range(int(num_cargas)),
    format_func=lambda idx: f"Carga q{idx+1} ({cargas[idx]['q_uc']} μC)"
)

num_puntos = st.sidebar.number_input("Puntos para calcular campo eléctrico:", min_value=3, max_value=8, value=3)
puntos_campo = []
error_punto_sobre_carga = False

for j in range(int(num_puntos)):
    st.sidebar.markdown(f"**Punto $P_{{{j+1}}}$**")
    c1, c2 = st.sidebar.columns(2)
    px = c1.number_input(f"Px{j+1} (m)", value=float(j + 0.5), key=f"px_{j}")
    py = c2.number_input(f"Py{j+1} (m)", value=1.5 if es_2d else 0.0, disabled=not es_2d, key=f"py_{j}")
    
    coord_p = (round(px, 6), round(py, 6))
    if coord_p in posiciones_vistas:
        error_punto_sobre_carga = True
    puntos_campo.append(np.array([px, py]))

# --- VALIDACIONES DE SEGURIDAD ---
if error_posicion:
    st.error("Error: Dos o más cargas están en la misma posición. Modifica las coordenadas.")
    st.stop()

if error_punto_sobre_carga:
    st.error("Error: Un punto de evaluación coincide con la posición de una carga (singularidad r = 0).")
    st.stop()

# --- CÁLCULOS ---
f_indiv, f_neta, f_mag, f_ang = calcular_fuerzas(cargas, indice_obj)

# --- VISUALIZACIÓN Y RESULTADOS ---
col_izq, col_der = st.columns([1.1, 1.2])

with col_izq:
    st.subheader(f"Resultados de Fuerza sobre $q_{{{indice_obj+1}}}$")
    
    for item in f_indiv:
        fx, fy = item['vector']
        if es_2d:
            st.write(f"- **Por $q_{{{item['desde_carga']}}}$** ($r = {item['distancia']:.3f}\\text{{ m}}$): "
                     f"$F_x = {fmt(fx)}\\text{{ N}}$, $F_y = {fmt(fy)}\\text{{ N}}$ | $|\\vec{{F}}| = {fmt(item['magnitud'])}\\text{{ N}}$")
        else:
            sentido = "Derecha (+x)" if fx > 0 else ("Izquierda (-x)" if fx < 0 else "Nula")
            st.write(f"- **Por $q_{{{item['desde_carga']}}}$** ($r = {item['distancia']:.3f}\\text{{ m}}$): "
                     f"$F = {fmt(abs(fx))}\\text{{ N}}$ hacia **{sentido}**")
            
    st.success(f"**Fuerza Neta:** $|\\vec{{F}}_{{\\text{{neta}}}}| = {fmt(f_mag)}\\text{{ N}}$")
    if es_2d:
        st.write(f"**Componentes:** $F_x = {fmt(f_neta[0])}\\text{{ N}}$, $F_y = {fmt(f_neta[1])}\\text{{ N}}$ | **Dirección:** ${f_ang:.2f}^\\circ$")
    else:
        sentido_neto = "Derecha (+x)" if f_neta[0] > 0 else ("Izquierda (-x)" if f_neta[0] < 0 else "Equilibrio (0 N)")
        st.write(f"**Sentido neto:** {sentido_neto}")

    st.subheader("Campo Eléctrico en los Puntos Definidos")
    resultados_puntos = []
    for j, pt in enumerate(puntos_campo):
        e_vec, e_mag, e_ang = calcular_campo_en_punto(cargas, pt)
        resultados_puntos.append((pt, e_vec, e_mag))
        if es_2d:
            st.write(f"- **$P_{{{j+1}}} ({pt[0]}, {pt[1]})$:** $E_x = {fmt(e_vec[0])}\\text{{ N/C}}$, $E_y = {fmt(e_vec[1])}\\text{{ N/C}}$ | "
                     f"$|\\vec{{E}}| = {fmt(e_mag)}\\text{{ N/C}}$ (${e_ang:.2f}^\\circ$)")
        else:
            sentido_e = "Derecha (+x)" if e_vec[0] > 0 else ("Izquierda (-x)" if e_vec[0] < 0 else "Nulo")
            st.write(f"- **$P_{{{j+1}}} (x={pt[0]})$:** $|\\vec{{E}}| = {fmt(e_mag)}\\text{{ N/C}}$ hacia **{sentido_e}**")

with col_der:
    st.subheader("Representación Gráfica")
    fig, ax = plt.subplots(figsize=(7, 6))
    
    # Determinar límites automáticos de la gráfica
    todas_x = [c['pos'][0] for c in cargas] + [p[0] for p in puntos_campo]
    todas_y = [c['pos'][1] for c in cargas] + [p[1] for p in puntos_campo]
    margen = 2.0
    xmin, xmax = min(todas_x) - margen, max(todas_x) + margen
    ymin, ymax = (min(todas_y) - margen, max(todas_y) + margen) if es_2d else (-2.0, 2.0)
    
    # 1. Líneas de campo eléctrico (solo en 2D)
    if es_2d:
        gx, gy = np.meshgrid(np.linspace(xmin, xmax, 25), np.linspace(ymin, ymax, 25))
        Ex_grid, Ey_grid = np.zeros_like(gx), np.zeros_like(gy)
        for c in cargas:
            dx = gx - c['pos'][0]
            dy = gy - c['pos'][1]
            r3 = (dx**2 + dy**2)**1.5 + 1e-9  # +1e-9 evita división por cero en la malla
            Ex_grid += 8.99e9 * c['q'] * dx / r3
            Ey_grid += 8.99e9 * c['q'] * dy / r3
        ax.streamplot(gx, gy, Ex_grid, Ey_grid, color='lightgray', linewidth=0.8, density=1.1)
    else:
        ax.axhline(0, color='black', linewidth=1, linestyle='--')

    # 2. Dibujar cargas
    for i, c in enumerate(cargas):
        color = 'red' if c['q'] > 0 else ('blue' if c['q'] < 0 else 'gray')
        signo = '+' if c['q'] > 0 else ('-' if c['q'] < 0 else '0')
        ax.scatter(c['pos'][0], c['pos'][1], color=color, s=250, zorder=5, edgecolors='black')
        ax.text(c['pos'][0], c['pos'][1], signo, color='white', ha='center', va='center', fontweight='bold', zorder=6)
        ax.annotate(f"q{i+1} ({c['q_uc']} μC)", (c['pos'][0], c['pos'][1] + 0.25), ha='center', fontsize=9, fontweight='bold')

    # 3. Dibujar vectores de fuerza (normalizados visualmente para que siempre sean legibles)
    pos_obj = cargas[indice_obj]['pos']
    escala_visual = 1.2
    
    for item in f_indiv:
        if item['magnitud'] > 0:
            u = item['vector'] / item['magnitud'] * escala_visual
            ax.quiver(pos_obj[0], pos_obj[1], u[0], u[1], angles='xy', scale_units='xy', scale=1,
                      color='orange', alpha=0.8, width=0.006, zorder=7, label='Fuerza individual')
            
    if f_mag > 0:
        u_neta = f_neta / f_mag * (escala_visual * 1.2)
        ax.quiver(pos_obj[0], pos_obj[1], u_neta[0], u_neta[1], angles='xy', scale_units='xy', scale=1,
                  color='purple', width=0.012, zorder=8, label='Fuerza Neta')

    # 4. Dibujar puntos de campo y sus vectores E
    for j, (pt, e_vec, e_mag) in enumerate(resultados_puntos):
        ax.scatter(pt[0], pt[1], color='green', marker='x', s=80, zorder=6)
        ax.annotate(f"P{j+1}", (pt[0], pt[1] - 0.3), color='green', ha='center', fontsize=9)
        if e_mag > 0:
            u_e = e_vec / e_mag * 0.9
            ax.quiver(pt[0], pt[1], u_e[0], u_e[1], angles='xy', scale_units='xy', scale=1,
                      color='green', width=0.007, zorder=7)

    # Evitar etiquetas duplicadas en la leyenda
    handles, labels = ax.get_legend_handles_labels()
    by_label = dict(zip(labels, handles))
    if by_label:
        ax.legend(by_label.values(), by_label.keys(), loc='upper right')

    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_xlabel("Posición X (m)")
    ax.set_ylabel("Posición Y (m)")
    ax.set_title(f"Diagrama de Cargas, Fuerzas sobre q{indice_obj+1} y Campo Eléctrico")
    ax.grid(True, linestyle=':', alpha=0.6)
    
    st.pyplot(fig)