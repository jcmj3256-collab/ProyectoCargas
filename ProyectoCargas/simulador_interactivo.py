import streamlit as st
import streamlit.components.v1 as components
from calculos import K

st.set_page_config(page_title="Simulador Electrostático Interactivo", layout="wide")

# Eliminar espacio vacío superior de Streamlit
st.markdown("""
    <style>
        .block-container {
            padding-top: 0.6rem !important;
            padding-bottom: 0.2rem !important;
            padding-left: 1.2rem !important;
            padding-right: 1.2rem !important;
        }
        header[data-testid="stHeader"] {
            height: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

html_simulador = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; }}
  body {{ margin: 0; padding: 0; background: transparent; color: #1e293b; }}
  
  .topbar {{
    display: flex; justify-content: space-between; align-items: center;
    padding: 6px 12px; background: #f8fafc; border: 1px solid #e2e8f0;
    border-radius: 8px; margin-bottom: 8px;
  }}
  .topbar h2 {{ margin: 0; font-size: 1.15rem; color: #0f172a; }}
  .topbar span {{ font-size: 0.8rem; color: #64748b; }}

  .layout {{
    display: grid;
    grid-template-columns: 350px 1fr;
    gap: 12px;
    height: 670px;
  }}

  /* Panel Izquierdo Compacto */
  .panel-izq {{
    display: flex; flex-direction: column; gap: 8px;
    overflow-y: auto; padding-right: 4px;
  }}
  .card {{
    background: #ffffff; border: 1px solid #e2e8f0;
    border-radius: 8px; padding: 9px 11px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.03);
  }}
  .card-title {{
    font-size: 0.82rem; font-weight: 700; color: #334155;
    margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center;
    text-transform: uppercase; letter-spacing: 0.3px;
  }}

  .controles-fila {{
    display: flex; gap: 6px; align-items: center; flex-wrap: wrap; font-size: 0.82rem;
  }}
  select, input[type="number"] {{
    padding: 3px 6px; border: 1px solid #cbd5e1; border-radius: 5px;
    font-size: 0.8rem; background: #fff; color: #0f172a;
  }}
  input[type="number"] {{ width: 58px; }}
  
  button {{
    padding: 4px 9px; border: 1px solid #cbd5e1; border-radius: 5px;
    background: #f1f5f9; color: #0f172a; font-size: 0.78rem; font-weight: 600;
    cursor: pointer; transition: background 0.15s;
  }}
  button:hover {{ background: #e2e8f0; }}
  button.btn-primario {{ background: #2563eb; color: white; border-color: #2563eb; }}
  button.btn-primario:hover {{ background: #1d4ed8; }}
  button.btn-peligro {{ color: #dc2626; border-color: #fecaca; background: #fef2f2; padding: 2px 6px; }}

  .tabla-inputs {{ width: 100%; border-collapse: collapse; font-size: 0.79rem; }}
  .tabla-inputs th {{ text-align: left; color: #64748b; font-weight: 600; padding-bottom: 3px; }}
  .tabla-inputs td {{ padding: 2px 2px; }}

  .badge-q {{
    display: inline-block; width: 22px; text-align: center; font-weight: 700;
    border-radius: 4px; padding: 1px 0; color: white; font-size: 0.75rem;
  }}

  /* Resultados numéricos compactos */
  .res-texto {{ font-size: 0.8rem; line-height: 1.45; color: #1e293b; }}
  .res-neta {{
    background: #f3e8ff; border-left: 3px solid #7e22ce;
    padding: 5px 8px; border-radius: 4px; margin: 5px 0;
    font-weight: 600; color: #581c87; font-size: 0.81rem;
  }}

  /* Panel Derecho: Gráfica Grande */
  .panel-der {{
    position: relative; background: #ffffff; border: 1px solid #cbd5e1;
    border-radius: 8px; overflow: hidden; display: flex; flex-direction: column;
  }}
  canvas {{ width: 100%; height: 100%; display: block; cursor: grab; }}
  canvas:active {{ cursor: grabbing; }}

  .leyenda-flotante {{
    position: absolute; top: 10px; right: 10px;
    background: rgba(255, 255, 255, 0.92); border: 1px solid #cbd5e1;
    border-radius: 6px; padding: 6px 10px; font-size: 0.76rem;
    pointer-events: none; line-height: 1.5;
  }}
  .dot {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 5px; }}
  .ayuda-flotante {{
    position: absolute; bottom: 8px; left: 10px;
    background: rgba(248, 250, 252, 0.9); border: 1px solid #e2e8f0;
    border-radius: 5px; padding: 3px 8px; font-size: 0.74rem; color: #475569;
    pointer-events: none;
  }}
</style>
</head>
<body>

<div class="topbar">
  <div>
    <h2>Simulador Interactivo de Cargas Eléctricas, Fuerzas y Campo Eléctrico</h2>
  </div>
  <span>Unidades: Cargas en <b>μC</b> | Posiciones en <b>m</b> | Arrastra cargas o puntos con el ratón</span>
</div>

<div class="layout">
  <!-- PANEL IZQUIERDO -->
  <div class="panel-izq">
    
    <!-- Configuración -->
    <div class="card">
      <div class="card-title">
        <span>1. Configuración</span>
        <button onclick="reiniciar()">↺ Reiniciar</button>
      </div>
      <div class="controles-fila">
        <label>Dimensión:
          <select id="sel-dim" onchange="cambiarDimension()">
            <option value="2D" selected>2D (Plano XY)</option>
            <option value="1D">1D (Eje X)</option>
          </select>
        </label>
        <label>Fuerza sobre:
          <select id="sel-obj" onchange="cambiarObjetivo()"></select>
        </label>
        <label style="margin-top:2px;">
          <input type="checkbox" id="chk-lineas" checked onchange="dibujar()"> Líneas de campo
        </label>
      </div>
    </div>

    <!-- Cargas -->
    <div class="card">
      <div class="card-title">
        <span>2. Cargas Puntuales</span>
        <button class="btn-primario" onclick="agregarCarga()">+ Carga</button>
      </div>
      <table class="tabla-inputs">
        <thead>
          <tr><th>Carga</th><th>q (μC)</th><th>x (m)</th><th id="th-y">y (m)</th><th></th></tr>
        </thead>
        <tbody id="tbody-cargas"></tbody>
      </table>
    </div>

    <!-- Puntos de Campo -->
    <div class="card">
      <div class="card-title">
        <span>3. Puntos de Campo (P)</span>
        <button onclick="agregarPunto()">+ Punto</button>
      </div>
      <table class="tabla-inputs">
        <thead>
          <tr><th>Punto</th><th>x (m)</th><th id="th-py">y (m)</th><th></th></tr>
        </thead>
        <tbody id="tbody-puntos"></tbody>
      </table>
    </div>

    <!-- Resultados Numéricos Compactos -->
    <div class="card" style="flex:1;">
      <div class="card-title"><span>4. Resultados en Tiempo Real</span></div>
      <div id="panel-resultados" class="res-texto"></div>
    </div>

  </div>

  <!-- PANEL DERECHO: GRÁFICA INTERACTIVA -->
  <div class="panel-der">
    <canvas id="lienzo"></canvas>
    <div class="leyenda-flotante">
      <div><span class="dot" style="background:#ef4444;"></span>Carga positiva (+q)</div>
      <div><span class="dot" style="background:#3b82f6;"></span>Carga negativa (-q)</div>
      <div><span class="dot" style="background:#f59e0b; border-radius:0; height:3px;"></span>Fuerza individual</div>
      <div><span class="dot" style="background:#7e22ce; border-radius:0; height:4px;"></span>Fuerza Neta</div>
      <div><span class="dot" style="background:#16a34a; border-radius:0; height:3px;"></span>Campo Eléctrico (E)</div>
    </div>
    <div class="ayuda-flotante">
      💡 <b>Clic y arrastrar:</b> mover carga o punto P  |  <b>Rueda del ratón:</b> Zoom
    </div>
  </div>
</div>

<script>
const K = {K};
let es2D = true;
let indiceObj = 0;
let escala = 58; // píxeles por metro
let offsetX = 0, offsetY = 0;

let cargas = [];
let puntos = [];
let arrastrando = null; // {{ tipo: 'carga'|'punto', idx: number }}

const canvas = document.getElementById('lienzo');
const ctx = canvas.getContext('2d');

function reiniciar() {{
  es2D = true;
  document.getElementById('sel-dim').value = '2D';
  document.getElementById('th-y').style.display = '';
  document.getElementById('th-py').style.display = '';
  indiceObj = 0;
  escala = 58;
  offsetX = -60;
  offsetY = 90;
  cargas = [
    {{ q_uc: 5.0,  x: 0.0, y: 0.0 }},
    {{ q_uc: -5.0, x: 3.0, y: 0.0 }},
    {{ q_uc: 5.0,  x: 0.0, y: 4.0 }}
  ];
  puntos = [
    {{ x: 1.5, y: 0.0 }},
    {{ x: 3.0, y: 4.0 }},
    {{ x: -2.0, y: 0.0 }}
  ];
  reconstruirTablas();
  dibujar();
}}

function fmtCientifico(val, dec = 3) {{
  if (Math.abs(val) < 1e-20) return `0.${{'0'.repeat(dec)}}`;
  const expStr = val.toExponential(dec);
  const [mantisa, exp] = expStr.split('e');
  const expInt = parseInt(exp, 10);
  if (expInt === 0) return mantisa;
  return `${{mantisa}} × 10<sup>${{expInt}}</sup>`;
}}

// --- CONVERSIÓN COORDENADAS MUNDO <-> PÍXELES ---
function mundoAPixel(wx, wy) {{
  const rect = canvas.getBoundingClientRect();
  const cx = rect.width / 2 + offsetX;
  const cy = rect.height / 2 + offsetY;
  return {{ x: cx + wx * escala, y: cy - wy * escala }};
}}

function pixelAMundo(px, py) {{
  const rect = canvas.getBoundingClientRect();
  const cx = rect.width / 2 + offsetX;
  const cy = rect.height / 2 + offsetY;
  return {{ x: (px - cx) / escala, y: (cy - py) / escala }};
}}

// --- MOTOR FÍSICO (IDÉNTICO A calculos.py) ---
function calcularFuerzasJS() {{
  const obj = cargas[indiceObj];
  const qObj = obj.q_uc * 1e-6;
  let fxNeta = 0, fyNeta = 0;
  const indiv = [];

  cargas.forEach((otra, i) => {{
    if (i === indiceObj) return;
    const dx = obj.x - otra.x;
    const dy = obj.y - otra.y;
    const r = Math.hypot(dx, dy);
    if (r < 1e-9) return;
    const qOtra = otra.q_uc * 1e-6;
    const factor = K * (qObj * qOtra) / (r * r * r);
    const fx = factor * dx;
    const fy = factor * dy;
    fxNeta += fx;
    fyNeta += fy;
    indiv.push({{ idx: i + 1, r, fx, fy, mag: Math.hypot(fx, fy) }});
  }});

  const magNeta = Math.hypot(fxNeta, fyNeta);
  const angNeta = Math.atan2(fyNeta, fxNeta) * 180 / Math.PI;
  return {{ indiv, fxNeta, fyNeta, magNeta, angNeta }};
}}

function calcularCampoJS(px, py) {{
  let ex = 0, ey = 0;
  for (const c of cargas) {{
    const dx = px - c.x;
    const dy = py - c.y;
    const r2 = dx * dx + dy * dy;
    if (r2 < 1e-9) return {{ ex: 0, ey: 0, mag: 0, ang: 0 }};
    const r = Math.sqrt(r2);
    const factor = K * (c.q_uc * 1e-6) / (r2 * r);
    ex += factor * dx;
    ey += factor * dy;
  }}
  const mag = Math.hypot(ex, ey);
  const ang = Math.atan2(ey, ex) * 180 / Math.PI;
  return {{ ex, ey, mag, ang }};
}}

// --- DIBUJO EN CANVAS A 60 FPS ---
function dibujar() {{
  const rect = canvas.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  if (canvas.width !== Math.floor(rect.width * dpr) || canvas.height !== Math.floor(rect.height * dpr)) {{
    canvas.width = Math.floor(rect.width * dpr);
    canvas.height = Math.floor(rect.height * dpr);
  }}
  ctx.save();
  ctx.scale(dpr, dpr);
  ctx.clearRect(0, 0, rect.width, rect.height);

  // 1. Cuadrícula y ejes
  const topLeft = pixelAMundo(0, 0);
  const botRight = pixelAMundo(rect.width, rect.height);
  const xMin = Math.floor(topLeft.x) - 1, xMax = Math.ceil(botRight.x) + 1;
  const yMin = Math.floor(botRight.y) - 1, yMax = Math.ceil(topLeft.y) + 1;

  ctx.strokeStyle = '#f1f5f9';
  ctx.lineWidth = 1;
  for (let gx = xMin; gx <= xMax; gx++) {{
    const p = mundoAPixel(gx, 0);
    ctx.beginPath(); ctx.moveTo(p.x, 0); ctx.lineTo(p.x, rect.height); ctx.stroke();
  }}
  for (let gy = yMin; gy <= yMax; gy++) {{
    const p = mundoAPixel(0, gy);
    ctx.beginPath(); ctx.moveTo(0, p.y); ctx.lineTo(rect.width, p.y); ctx.stroke();
  }}

  // Ejes principales
  const origen = mundoAPixel(0, 0);
  ctx.strokeStyle = '#94a3b8';
  ctx.lineWidth = 1.3;
  ctx.beginPath(); ctx.moveTo(0, origen.y); ctx.lineTo(rect.width, origen.y); ctx.stroke();
  if (es2D) {{
    ctx.beginPath(); ctx.moveTo(origen.x, 0); ctx.lineTo(origen.x, rect.height); ctx.stroke();
  }}

  // Etiquetas numéricas de ejes
  ctx.fillStyle = '#64748b';
  ctx.font = '11px sans-serif';
  for (let gx = xMin; gx <= xMax; gx++) {{
    if (gx === 0) continue;
    const p = mundoAPixel(gx, 0);
    ctx.fillText(gx, p.x - 4, origen.y + 14);
  }}
  if (es2D) {{
    for (let gy = yMin; gy <= yMax; gy++) {{
      if (gy === 0) continue;
      const p = mundoAPixel(0, gy);
      ctx.fillText(gy, origen.x + 6, p.y + 4);
    }}
  }}

  // 2. Líneas de campo eléctrico en 2D (trazado rápido Runge-Kutta)
  if (es2D && document.getElementById('chk-lineas').checked) {{
    dibujarLineasCampo();
  }}

  // 3. Cálculos físicos
  const resF = calcularFuerzasJS();
  const obj = cargas[indiceObj];
  const pObj = mundoAPixel(obj.x, obj.y);

  // Flechas de fuerza individual (naranja)
  resF.indiv.forEach(item => {{
    if (item.mag > 0) {{
      const ux = item.fx / item.mag;
      const uy = item.fy / item.mag;
      dibujarFlecha(pObj.x, pObj.y, pObj.x + ux * 68, pObj.y - uy * 68, '#f59e0b', 2.4);
    }}
  }});

  // Flecha de Fuerza Neta (morada)
  if (resF.magNeta > 0) {{
    const ux = resF.fxNeta / resF.magNeta;
    const uy = resF.fyNeta / resF.magNeta;
    dibujarFlecha(pObj.x, pObj.y, pObj.x + ux * 88, pObj.y - uy * 88, '#7e22ce', 3.8);
  }}

  // 4. Puntos de campo P_j y sus vectores E (verde)
  const resPuntos = [];
  puntos.forEach((pt, j) => {{
    const eRes = calcularCampoJS(pt.x, pt.y);
    resPuntos.push(eRes);
    const pp = mundoAPixel(pt.x, pt.y);

    if (eRes.mag > 0) {{
      const ux = eRes.ex / eRes.mag;
      const uy = eRes.ey / eRes.mag;
      dibujarFlecha(pp.x, pp.y, pp.x + ux * 55, pp.y - uy * 55, '#16a34a', 2.5);
    }}

    // Cruz verde P
    ctx.strokeStyle = '#15803d';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(pp.x - 6, pp.y - 6); ctx.lineTo(pp.x + 6, pp.y + 6);
    ctx.moveTo(pp.x + 6, pp.y - 6); ctx.lineTo(pp.x - 6, pp.y + 6);
    ctx.stroke();

    ctx.fillStyle = '#15803d';
    ctx.font = 'bold 12px sans-serif';
    ctx.fillText(`P${{j+1}} (${{pt.x.toFixed(1)}}, ${{pt.y.toFixed(1)}})`, pp.x - 22, pp.y + 18);
  }});

  // 5. Dibujar cargas puntuales
  cargas.forEach((c, i) => {{
    const pc = mundoAPixel(c.x, c.y);
    const radio = 15;
    ctx.beginPath();
    ctx.arc(pc.x, pc.y, radio, 0, Math.PI * 2);
    ctx.fillStyle = c.q_uc > 0 ? '#ef4444' : (c.q_uc < 0 ? '#3b82f6' : '#64748b');
    ctx.fill();

    ctx.lineWidth = (i === indiceObj) ? 3.2 : 1.5;
    ctx.strokeStyle = (i === indiceObj) ? '#facc15' : '#0f172a';
    ctx.stroke();

    // Signo + / -
    ctx.fillStyle = 'white';
    ctx.font = 'bold 15px sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(c.q_uc > 0 ? '+' : (c.q_uc < 0 ? '−' : '0'), pc.x, pc.y);

    // Etiqueta superior
    ctx.fillStyle = '#0f172a';
    ctx.font = 'bold 11.5px sans-serif';
    ctx.fillText(`q${{i+1}} (${{c.q_uc}} μC)`, pc.x, pc.y - 23);
    ctx.font = '10.5px sans-serif';
    ctx.fillStyle = '#475569';
    ctx.fillText(`(${{c.x.toFixed(1)}}, ${{c.y.toFixed(1)}})`, pc.x, pc.y + 24);
  }});

  ctx.restore();
  actualizarPanelResultados(resF, resPuntos);
}}

function dibujarFlecha(x1, y1, x2, y2, color, grosor) {{
  const ang = Math.atan2(y2 - y1, x2 - x1);
  const headLen = 10 + grosor;
  ctx.save();
  ctx.strokeStyle = color;
  ctx.fillStyle = color;
  ctx.lineWidth = grosor;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();

  ctx.beginPath();
  ctx.moveTo(x2, y2);
  ctx.lineTo(x2 - headLen * Math.cos(ang - Math.PI / 6), y2 - headLen * Math.sin(ang - Math.PI / 6));
  ctx.lineTo(x2 - headLen * Math.cos(ang + Math.PI / 6), y2 - headLen * Math.sin(ang + Math.PI / 6));
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}}

function dibujarLineasCampo() {{
  const positivas = cargas.filter(c => c.q_uc > 0);
  const semillas = positivas.length > 0 ? positivas : cargas.filter(c => c.q_uc < 0);
  const dirSigno = positivas.length > 0 ? 1 : -1;
  const numRayos = 14;

  ctx.strokeStyle = '#cbd5e1';
  ctx.lineWidth = 1.1;

  for (const c of semillas) {{
    for (let k = 0; k < numRayos; k++) {{
      const ang = (2 * Math.PI * k) / numRayos;
      let wx = c.x + 0.25 * Math.cos(ang);
      let wy = c.y + 0.25 * Math.sin(ang);
      let pIni = mundoAPixel(wx, wy);

      ctx.beginPath();
      ctx.moveTo(pIni.x, pIni.y);

      for (let paso = 0; paso < 95; paso++) {{
        const e = calcularCampoJS(wx, wy);
        if (e.mag < 1e-3) break;
        const step = 0.14 * dirSigno;
        wx += (e.ex / e.mag) * step;
        wy += (e.ey / e.mag) * step;

        const p = mundoAPixel(wx, wy);
        ctx.lineTo(p.x, p.y);

        // Detener si llega cerca de otra carga
        let toco = false;
        for (const otra of cargas) {{
          if (Math.hypot(wx - otra.x, wy - otra.y) < 0.22) {{ toco = true; break; }}
        }}
        if (toco) break;
      }}
      ctx.stroke();
    }}
  }}
}}

function actualizarPanelResultados(resF, resPuntos) {{
  let html = `<b>Fuerzas sobre q<sub>${{indiceObj+1}}</sub>:</b><br>`;
  resF.indiv.forEach(item => {{
    if (es2D) {{
      html += `• Por q<sub>${{item.idx}}</sub> (r=${{item.r.toFixed(2)}}m): |F| = ${{fmtCientifico(item.mag)}} N<br>`;
    }} else {{
      const sent = item.fx > 0 ? 'Derecha (+x)' : (item.fx < 0 ? 'Izquierda (-x)' : '0');
      html += `• Por q<sub>${{item.idx}}</sub> (r=${{item.r.toFixed(2)}}m): F = ${{fmtCientifico(Math.abs(item.fx))}} N (${{sent}})<br>`;
    }}
  }});

  html += `<div class="res-neta">Fuerza Neta: |F| = ${{fmtCientifico(resF.magNeta)}} N<br>`;
  if (es2D) {{
    html += `<span style="font-weight:400;">F<sub>x</sub> = ${{fmtCientifico(resF.fxNeta)}} N, F<sub>y</sub> = ${{fmtCientifico(resF.fyNeta)}} N (${{resF.angNeta.toFixed(1)}}°)</span></div>`;
  }} else {{
    const sentN = resF.fxNeta > 0 ? 'Derecha (+x)' : (resF.fxNeta < 0 ? 'Izquierda (-x)' : 'Equilibrio');
    html += `<span style="font-weight:400;">Sentido: ${{sentN}}</span></div>`;
  }}

  html += `<b>Campo Eléctrico (E):</b><br>`;
  resPuntos.forEach((e, j) => {{
    if (es2D) {{
      html += `• P<sub>${{j+1}}</sub>: |E| = ${{fmtCientifico(e.mag)}} N/C (${{e.ang.toFixed(1)}}°)<br>`;
    }} else {{
      const sentE = e.ex > 0 ? '+x' : (e.ex < 0 ? '-x' : '0');
      html += `• P<sub>${{j+1}}</sub>: |E| = ${{fmtCientifico(e.mag)}} N/C (${{sentE}})<br>`;
    }}
  }});
  document.getElementById('panel-resultados').innerHTML = html;
}}

// --- CONTROLES Y TABLAS SINCRONIZADAS ---
function reconstruirTablas() {{
  // Selector carga objetivo
  const selObj = document.getElementById('sel-obj');
  selObj.innerHTML = cargas.map((c, i) => `<option value="${{i}}" ${{i === indiceObj ? 'selected' : ''}}>q${{i+1}}</option>`).join('');

  // Tabla cargas
  const tbodyC = document.getElementById('tbody-cargas');
  tbodyC.innerHTML = cargas.map((c, i) => {{
    const color = c.q_uc > 0 ? '#ef4444' : (c.q_uc < 0 ? '#3b82f6' : '#64748b');
    const btnDel = cargas.length > (es2D ? 3 : 2) ? `<button class="btn-peligro" onclick="eliminarCarga(${{i}})">✕</button>` : '';
    return `<tr>
      <td><span class="badge-q" style="background:${{color}}">q${{i+1}}</span></td>
      <td><input type="number" step="0.5" value="${{c.q_uc}}" onchange="editarCarga(${{i}}, 'q_uc', this.value)"></td>
      <td><input type="number" step="0.2" id="inp-cx-${{i}}" value="${{c.x.toFixed(1)}}" onchange="editarCarga(${{i}}, 'x', this.value)"></td>
      <td style="display:${{es2D ? '' : 'none'}}"><input type="number" step="0.2" id="inp-cy-${{i}}" value="${{c.y.toFixed(1)}}" onchange="editarCarga(${{i}}, 'y', this.value)"></td>
      <td>${{btnDel}}</td>
    </tr>`;
  }}).join('');

  // Tabla puntos
  const tbodyP = document.getElementById('tbody-puntos');
  tbodyP.innerHTML = puntos.map((p, j) => {{
    const btnDel = puntos.length > 3 ? `<button class="btn-peligro" onclick="eliminarPunto(${{j}})">✕</button>` : '';
    return `<tr>
      <td><b style="color:#15803d;">P${{j+1}}</b></td>
      <td><input type="number" step="0.2" id="inp-px-${{j}}" value="${{p.x.toFixed(1)}}" onchange="editarPunto(${{j}}, 'x', this.value)"></td>
      <td style="display:${{es2D ? '' : 'none'}}"><input type="number" step="0.2" id="inp-py-${{j}}" value="${{p.y.toFixed(1)}}" onchange="editarPunto(${{j}}, 'y', this.value)"></td>
      <td>${{btnDel}}</td>
    </tr>`;
  }}).join('');
}}

function sincronizarInputsCoords() {{
  cargas.forEach((c, i) => {{
    const ix = document.getElementById(`inp-cx-${{i}}`);
    const iy = document.getElementById(`inp-cy-${{i}}`);
    if (ix) ix.value = c.x.toFixed(1);
    if (iy) iy.value = c.y.toFixed(1);
  }});
  puntos.forEach((p, j) => {{
    const ix = document.getElementById(`inp-px-${{j}}`);
    const iy = document.getElementById(`inp-py-${{j}}`);
    if (ix) ix.value = p.x.toFixed(1);
    if (iy) iy.value = p.y.toFixed(1);
  }});
}}

function editarCarga(idx, campo, val) {{
  const num = parseFloat(val);
  if (isNaN(num)) return;
  cargas[idx][campo] = num;
  if (campo === 'q_uc') reconstruirTablas();
  dibujar();
}}

function editarPunto(idx, campo, val) {{
  const num = parseFloat(val);
  if (isNaN(num)) return;
  puntos[idx][campo] = num;
  dibujar();
}}

function agregarCarga() {{
  if (cargas.length >= 8) return;
  cargas.push({{ q_uc: 4.0, x: cargas.length * 1.2, y: es2D ? 1.5 : 0.0 }});
  reconstruirTablas();
  dibujar();
}}

function eliminarCarga(idx) {{
  cargas.splice(idx, 1);
  if (indiceObj >= cargas.length) indiceObj = 0;
  reconstruirTablas();
  dibujar();
}}

function agregarPunto() {{
  if (puntos.length >= 8) return;
  puntos.push({{ x: 1.0 + puntos.length * 0.5, y: es2D ? -1.5 : 0.0 }});
  reconstruirTablas();
  dibujar();
}}

function eliminarPunto(idx) {{
  puntos.splice(idx, 1);
  reconstruirTablas();
  dibujar();
}}

function cambiarDimension() {{
  es2D = document.getElementById('sel-dim').value === '2D';
  document.getElementById('th-y').style.display = es2D ? '' : 'none';
  document.getElementById('th-py').style.display = es2D ? '' : 'none';
  if (!es2D) {{
    cargas.forEach((c, i) => {{ c.y = 0; }});
    puntos.forEach(p => {{ p.y = 0; }});
  }}
  reconstruirTablas();
  dibujar();
}}

function cambiarObjetivo() {{
  indiceObj = parseInt(document.getElementById('sel-obj').value, 10);
  dibujar();
}}

// --- EVENTOS DE RATÓN (ARRASTRAR Y ZOOM INSTANTÁNEO) ---
canvas.addEventListener('mousedown', (e) => {{
  const rect = canvas.getBoundingClientRect();
  const mx = e.clientX - rect.left;
  const my = e.clientY - rect.top;

  for (let i = 0; i < cargas.length; i++) {{
    const p = mundoAPixel(cargas[i].x, cargas[i].y);
    if (Math.hypot(mx - p.x, my - p.y) <= 18) {{
      arrastrando = {{ tipo: 'carga', idx: i }};
      return;
    }}
  }}
  for (let j = 0; j < puntos.length; j++) {{
    const p = mundoAPixel(puntos[j].x, puntos[j].y);
    if (Math.hypot(mx - p.x, my - p.y) <= 16) {{
      arrastrando = {{ tipo: 'punto', idx: j }};
      return;
    }}
  }}
}});

window.addEventListener('mousemove', (e) => {{
  if (!arrastrando) return;
  const rect = canvas.getBoundingClientRect();
  const m = pixelAMundo(e.clientX - rect.left, e.clientY - rect.top);
  const nx = Math.round(m.x * 10) / 10;
  const ny = es2D ? Math.round(m.y * 10) / 10 : 0.0;

  // Evitar colisión r = 0 con cualquier carga
  for (let k = 0; k < cargas.length; k++) {{
    if (arrastrando.tipo === 'carga' && k === arrastrando.idx) continue;
    if (Math.hypot(nx - cargas[k].x, ny - cargas[k].y) < 0.25) return;
  }}

  if (arrastrando.tipo === 'carga') {{
    cargas[arrastrando.idx].x = nx;
    cargas[arrastrando.idx].y = ny;
  }} else {{
    puntos[arrastrando.idx].x = nx;
    puntos[arrastrando.idx].y = ny;
  }}
  sincronizarInputsCoords();
  dibujar();
}});

window.addEventListener('mouseup', () => {{ arrastrando = null; }});

canvas.addEventListener('wheel', (e) => {{
  e.preventDefault();
  const factor = e.deltaY < 0 ? 1.1 : 0.9;
  escala = Math.max(20, Math.min(180, escala * factor));
  dibujar();
}}, {{ passive: false }});

window.addEventListener('resize', dibujar);
reiniciar();
</script>
</body>
</html>
"""

components.html(html_simulador, height=735, scrolling=False)