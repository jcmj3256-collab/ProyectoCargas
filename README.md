# Proyecto Cargas

# Simulador de Cargas Eléctricas, Fuerzas y Campo Eléctrico

**Asignatura:** Mecánica y Electromagnetismo (Tercer Parcial)  
**Integrantes:** Muñoz Jaimes Jose Carlos - 2026630430  
**Grupo:** 2CV2

## Descripción
Aplicación interactiva desarrollada en Python para simular sistemas de cargas eléctricas puntuales en 1D (eje $x$) y 2D (plano $xy$). El programa aplica la ley de Coulomb y el principio de superposición para calcular:
- Distancias y fuerzas electrostáticas individuales sobre una carga seleccionada.
- Fuerza neta resultante (componentes, magnitud y dirección/sentido).
- Campo eléctrico total en al menos tres puntos definidos por el usuario.
- Visualización gráfica de las cargas, vectores de fuerza, vectores de campo y líneas de campo eléctrico.

## Tecnologías y Librerías
- **Lenguaje:** Python 3
- **Librerías:**
  - `streamlit`: Interfaz web interactiva local.
  - `numpy`: Cálculo vectorial y operaciones numéricas.
  - `matplotlib`: Generación de gráficas de cargas, vectores (`quiver`) y líneas de campo (`streamplot`).

## Estructura del Proyecto
- `calculos.py`: Módulo con las funciones del modelo físico (ley de Coulomb vectorial, superposición de fuerzas y cálculo de campo eléctrico).
- `interfaz.py`: Interfaz de usuario en Streamlit, validaciones de entrada (posiciones únicas y prevención de singularidades) y renderizado gráfico.
- `requerimientos.txt`: Lista de dependencias necesarias para ejecutar el proyecto.

## Instalación y Ejecución

1. Clonar o descargar este repositorio y abrir una terminal dentro de la carpeta del proyecto.
2. Instalar las librerías necesarias:
   ```powershell
   python -m pip install -r requerimientos.txt
