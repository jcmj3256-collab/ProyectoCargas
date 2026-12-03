# Simulador de Cargas Eléctricas, Fuerzas y Campo Eléctrico

**Asignatura:** Mecánica y Electromagnetismo (Tercer Parcial)  
**Integrante:** Muñoz Jaimes Jose Carlos  
**Grupo:** 2CV2  
**Profesor:** David Coyac  

## Descripción
Aplicación interactiva en Python que simula sistemas de cargas eléctricas puntuales en 1D y 2D, calculando fuerzas individuales, fuerza neta y campo eléctrico mediante la ley de Coulomb y el principio de superposición.

## Lenguaje y Librerías
- **Python 3**
- `streamlit`: Interfaz web interactiva local.
- `numpy`: Cálculo vectorial.
- `matplotlib`: Gráficas de cargas, vectores (`quiver`) y líneas de campo (`streamplot`).

## Estructura del Repositorio
- `ProyectoCargas/calculos.py`: Motor físico (ley de Coulomb vectorial, superposición y campo eléctrico).
- `ProyectoCargas/interfaz.py`: Interfaz gráfica en Streamlit, validaciones y renderizado visual.
- `ProyectoCargas/requerimientos.txt`: Dependencias del proyecto.
- `ProyectoCargas.pdf`: Reporte completo con fundamento teórico, casos de prueba y cálculos manuales.

## Instalación (Primera vez)
1. Abre una terminal dentro de la carpeta del código fuente (`ProyectoCargas`):
   ```powershell
   cd ProyectoCargas
   ```
2. Instala las librerías necesarias:
   ```powershell
   python -m pip install -r requerimientos.txt
   ```

## Ejecución (Cuando las librerías ya están instaladas)
1. Dentro de la carpeta `ProyectoCargas`, ejecuta:
   ```powershell
   python -m streamlit run interfaz.py
   ```
2. El programa se abrirá automáticamente en tu navegador. *(Presiona `Ctrl + C` en la terminal para detenerlo).*

## Ejemplo de Uso
1. Selecciona **1D** o **2D** en el panel lateral y define el número de cargas.
2. Ingresa cada carga en $\mu\text{C}$ y sus coordenadas en $\text{m}$ (ej. en 2D: $q_1 = +5\,\mu\text{C}$ en $(0,0)$, $q_2 = -5\,\mu\text{C}$ en $(3,0)$, $q_3 = +5\,\mu\text{C}$ en $(0,4)$).
3. Elige la carga objetivo y define al menos 3 puntos ($P_1, P_2, P_3$) para visualizar las fuerzas y el campo eléctrico resultante.
