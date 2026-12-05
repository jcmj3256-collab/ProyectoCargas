import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from calculos import calcular_fuerzas, calcular_campo_en_punto

def fmt(valor, decimales=3):
    """Convierte un número flotante a notación científica LaTeX: a × 10^b"""
    if valor == 0:
        return f"0.{'0'*decimales}"
    texto = f"{valor:.{decimales}e}"
    mantisa, exponente = texto.split('e')
    exp_int = int(exponente)
    if exp_int == 0:
        return mantisa
    return f"{mantisa} \\times 10^{{{exp_int}}}"

st.set_page_config(page_title="Simulador Electrostático", layout="wide")

# --- CSS: APROVECHAR ESPACIO SUPERIOR Y OCULTAR ENLACES ANCLA DE ENCABEZADOS ---
st.markdown("""
    <style>
        .block-container {
            padding-top: 1.1rem;
            padding-bottom: 1.5rem;
            max-width: 1150px;
        }
        h1 {
            font-size: 1.6rem !important;
            margin-bottom: 0.1rem !important;
        }
        [data-testid="stHeaderActionElements"] {
            display: none !important;
        }
    </style>
""", unsafe_allow_html=True)

st.title("Simulador de Cargas Eléctricas, Fuerzas y Campo Eléctrico")
st.caption("Unidades de entrada: Cargas en microcoulombs (μC) y Posiciones en metros (m).")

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
    
    coord_tupla = (round(x, 6), round(y, 6))
    if coord_tupla in posiciones_vistas:
        error_posicion = True
    posiciones_vistas.add(coord_tupla)
    
    cargas.append({
        'q_uc': q_uc,
        'q': q_uc * 1e-6,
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
resultados_puntos = []
for pt in puntos_campo:
    e_vec, e_mag, e_ang = calcular_campo_en_punto(cargas, pt)
    resultados_puntos.append((pt, e_vec, e_mag, e_ang))

# Límites compartidos para ambas gráficas
todas_x = [c['pos'][0] for c in cargas] + [p[0] for p in puntos_campo]
todas_y = [c['pos'][1] for c in cargas] + [p[1] for p in puntos_campo]
margen = 2.0
xmin, xmax = min(todas_x) - margen, max(todas_x) + margen
ymin, ymax = (min(todas_y) - margen, max(todas_y) + margen) if es_2d else (-2.0, 2.0)

def dibujar_cargas_base(ax):
    """Dibuja las cargas puntuales y ejes base en cualquiera de las dos gráficas."""
    if not es_2d:
        ax.axhline(0, color='black', linewidth=1, linestyle='--')
    for i, c in enumerate(cargas):
        color = 'red' if c['q'] > 0 else ('blue' if c['q'] < 0 else 'gray')
        signo = '+' if c['q'] > 0 else ('-' if c['q'] < 0 else '0')
        borde = 'gold' if i == indice_obj else 'black'
        grosor = 2.5 if i == indice_obj else 1.2
        ax.scatter(c['pos'][0], c['pos'][1], color=color, s=280, zorder=5, edgecolors=borde, linewidths=grosor)
        ax.text(c['pos'][0], c['pos'][1], signo, color='white', ha='center', va='center', fontweight='bold', zorder=6)
        ax.annotate(f"q{i+1} ({c['q_uc']} μC)", (c['pos'][0], c['pos'][1] + 0.25), ha='center', fontsize=9.5, fontweight='bold')

# ==============================================================================
# BLOQUE 1: GRÁFICA GRANDE DE FUERZAS + RESULTADOS DEBAJO
# ==============================================================================
st.subheader(f"1. Fuerzas Electrostáticas sobre q{indice_obj+1}")

fig_f, ax_f = plt.subplots(figsize=(11.5, 5.2))
dibujar_cargas_base(ax_f)

pos_obj = cargas[indice_obj]['pos']
escala_visual = 1.25

for item in f_indiv:
    if item['magnitud'] > 0:
        u = item['vector'] / item['magnitud'] * escala_visual
        ax_f.quiver(pos_obj[0], pos_obj[1], u[0], u[1], angles='xy', scale_units='xy', scale=1,
                    color='orange', alpha=0.85, width=0.005, zorder=7, label='Fuerza individual')

if f_mag > 0:
    u_neta = f_neta / f_mag * (escala_visual * 1.25)
    ax_f.quiver(pos_obj[0], pos_obj[1], u_neta[0], u_neta[1], angles='xy', scale_units='xy', scale=1,
                color='purple', width=0.009, zorder=8, label='Fuerza Neta')

handles_f, labels_f = ax_f.get_legend_handles_labels()
by_label_f = dict(zip(labels_f, handles_f))
if by_label_f:
    ax_f.legend(by_label_f.values(), by_label_f.keys(), loc='upper right', fontsize=9)

ax_f.set_xlim(xmin, xmax)
ax_f.set_ylim(ymin, ymax)
ax_f.set_xlabel("Posición X (m)")
ax_f.set_ylabel("Posición Y (m)")
ax_f.set_title(f"Diagrama de Fuerzas sobre q{indice_obj+1}")
ax_f.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
st.pyplot(fig_f, use_container_width=True)

with st.container(border=True):
    st.markdown(f"**Resultados de Fuerza sobre $q_{{{indice_obj+1}}}$:**")
    lineas_f = []
    for item in f_indiv:
        fx, fy = item['vector']
        if es_2d:
            lineas_f.append(
                f"- **Por $q_{{{item['desde_carga']}}}$** ($r = {item['distancia']:.2f}\\text{{ m}}$): "
                f"$F_x = {fmt(fx)}\\text{{ N}}$, $F_y = {fmt(fy)}\\text{{ N}}$ $\\rightarrow$ $|\\vec{{F}}| = {fmt(item['magnitud'])}\\text{{ N}}$"
            )
        else:
            sentido = "Derecha (+x)" if fx > 0 else ("Izquierda (-x)" if fx < 0 else "Nula")
            lineas_f.append(
                f"- **Por $q_{{{item['desde_carga']}}}$** ($r = {item['distancia']:.2f}\\text{{ m}}$): "
                f"$F = {fmt(abs(fx))}\\text{{ N}}$ ({sentido})"
            )
    st.markdown("\n".join(lineas_f))

    st.success(f"**Fuerza Neta:** $|\\vec{{F}}_{{\\text{{neta}}}}| = {fmt(f_mag)}\\text{{ N}}$")
    if es_2d:
        st.markdown(
            f"**Componentes:** $F_x = {fmt(f_neta[0])}\\text{{ N}}$, $F_y = {fmt(f_neta[1])}\\text{{ N}}$ "
            f"| **Dirección:** ${f_ang:.2f}^\\circ$"
        )
    else:
        sentido_neto = "Derecha (+x)" if f_neta[0] > 0 else ("Izquierda (-x)" if f_neta[0] < 0 else "Equilibrio (0 N)")
        st.markdown(f"**Sentido neto:** {sentido_neto}")

st.divider()

# ==============================================================================
# BLOQUE 2: GRÁFICA GRANDE DE CAMPO ELÉCTRICO + RESULTADOS DEBAJO
# ==============================================================================
st.subheader("2. Campo Eléctrico en los Puntos Definidos")

fig_e, ax_e = plt.subplots(figsize=(11.5, 5.2))

if es_2d:
    gx, gy = np.meshgrid(np.linspace(xmin, xmax, 30), np.linspace(ymin, ymax, 30))
    Ex_grid, Ey_grid = np.zeros_like(gx), np.zeros_like(gy)
    for c in cargas:
        dx = gx - c['pos'][0]
        dy = gy - c['pos'][1]
        r3 = (dx**2 + dy**2)**1.5 + 1e-9
        Ex_grid += 8.99e9 * c['q'] * dx / r3
        Ey_grid += 8.99e9 * c['q'] * dy / r3
    ax_e.streamplot(gx, gy, Ex_grid, Ey_grid, color='lightgray', linewidth=0.9, density=1.25)

dibujar_cargas_base(ax_e)

for j, (pt, e_vec, e_mag, _) in enumerate(resultados_puntos):
    ax_e.scatter(pt[0], pt[1], color='green', marker='x', s=95, zorder=6)
    ax_e.annotate(f"P{j+1}", (pt[0], pt[1] - 0.3), color='green', ha='center', fontsize=9.5, fontweight='bold')
    if e_mag > 0:
        u_e = e_vec / e_mag * 0.95
        ax_e.quiver(pt[0], pt[1], u_e[0], u_e[1], angles='xy', scale_units='xy', scale=1,
                    color='green', width=0.006, zorder=7, label='Campo Eléctrico E')

handles_e, labels_e = ax_e.get_legend_handles_labels()
by_label_e = dict(zip(labels_e, handles_e))
if by_label_e:
    ax_e.legend(by_label_e.values(), by_label_e.keys(), loc='upper right', fontsize=9)

ax_e.set_xlim(xmin, xmax)
ax_e.set_ylim(ymin, ymax)
ax_e.set_xlabel("Posición X (m)")
ax_e.set_ylabel("Posición Y (m)")
ax_e.set_title("Diagrama de Campo Eléctrico en los Puntos Definidos")
ax_e.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
st.pyplot(fig_e, use_container_width=True)

with st.container(border=True):
    st.markdown("**Resultados de Campo Eléctrico ($\\vec{E}$):**")
    lineas_e = []
    for j, (pt, e_vec, e_mag, e_ang) in enumerate(resultados_puntos):
        if es_2d:
            lineas_e.append(
                f"- **$P_{{{j+1}}}({pt[0]}, {pt[1]})$:** $E_x = {fmt(e_vec[0])}\\text{{ N/C}}$, $E_y = {fmt(e_vec[1])}\\text{{ N/C}}$ "
                f"$\\rightarrow$ $|\\vec{{E}}| = {fmt(e_mag)}\\text{{ N/C}}$ (${e_ang:.2f}^\\circ$)"
            )
        else:
            sentido_e = "Derecha (+x)" if e_vec[0] > 0 else ("Izquierda (-x)" if e_vec[0] < 0 else "Nulo")
            lineas_e.append(
                f"- **$P_{{{j+1}}}(x = {pt[0]})$:** $|\\vec{{E}}| = {fmt(e_mag)}\\text{{ N/C}}$ ({sentido_e})"
            )
    st.markdown("\n".join(lineas_e))