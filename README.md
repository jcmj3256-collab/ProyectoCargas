# Simulador de Cargas Eléctricas, Fuerzas y Campo Eléctrico

**Asignatura:** Mecánica y Electromagnetismo (Tercer Parcial)  
**Integrantes:** Muñoz Jaimes Jose Carlos  
**Grupo:** 2CV2  
**Profesor:** David Coyac  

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

## Estructura del Repositorio
- `ProyectoCargas/calculos.py`: Módulo con las funciones del modelo físico (ley de Coulomb vectorial, superposición de fuerzas y cálculo de campo eléctrico).
- `ProyectoCargas/interfaz.py`: Interfaz de usuario en Streamlit, validaciones de entrada (posiciones únicas y prevención de singularidades) y renderizado gráfico.
- `ProyectoCargas/requerimientos.txt`: Lista de dependencias necesarias para ejecutar el proyecto.
- `ProyectoCargas.pdf`: Reporte técnico con el fundamento teórico, casos de prueba, cálculos manuales y análisis físico.

---

## Ejecución Rápida (Si las librerías ya están instaladas)

Si ya cuentas con `streamlit`, `numpy` y `matplotlib` instalados en tu entorno de Python:

1. Abre una terminal (PowerShell o terminal de VS Code) dentro de la carpeta `ProyectoCargas` (donde está `interfaz.py`):
   ```powershell
   cd ProyectoCargas
