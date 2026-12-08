# Simulador de Cargas Eléctricas, Fuerzas y Campo Eléctrico

**Asignatura:** Mecánica y Electromagnetismo (Tercer Parcial)  
**Integrante:** Muñoz Jaimes Jose Carlos  
**Grupo:** 2CV2  
**Profesor:** David Coyac Correa    

## Descripción

Aplicación interactiva desarrollada en Python para simular sistemas de cargas eléctricas puntuales en 1D (eje $x$) y 2D (plano $xy$). Aplica la ley de Coulomb vectorial y el principio de superposición para calcular y visualizar:

* Distancias y fuerzas electrostáticas individuales sobre una carga seleccionada.
* Fuerza neta resultante (componentes, magnitud y dirección/sentido).
* Campo eléctrico total en al menos tres puntos definidos por el usuario.
* **Modo Analítico (`interfaz.py`):** Gráficas separadas de gran formato para fuerzas electrostáticas y campo eléctrico, con resultados numéricos detallados en notación científica.
* **Modo Interactivo en Tiempo Real (`simulador_interactivo.py`):** Lienzo dinámico HTML5 Canvas integrado en Streamlit que permite arrastrar cargas y puntos con el ratón a 60 FPS, hacer zoom y recalcular vectores instantáneamente.

## Estructura del Repositorio

* `ProyectoCargas/calculos.py`: Motor matemático con la ley de Coulomb vectorial, superposición de fuerzas y cálculo de campo eléctrico.
* `ProyectoCargas/interfaz.py`: Interfaz principal en Streamlit con gráficas independientes de fuerza y campo eléctrico.
* `ProyectoCargas/simulador_interactivo.py`: Versión interactiva en tiempo real (arrastrar cargas/puntos y zoom con rueda del ratón).
* `ProyectoCargas/requerimientos.txt`: Dependencias necesarias (`streamlit`, `numpy`, `matplotlib`).
* `ProyectoCargas.pdf`: Reporte técnico con fundamento teórico, verificación manual de casos de prueba y análisis físico.

## Ejecución Rápida (Cuando las librerías ya están instaladas)

1. Abre una terminal (PowerShell o terminal de VS Code) y entra a la carpeta del código fuente:

```bash
cd ProyectoCargas
```

2. Ejecuta cualquiera de los dos modos según lo que necesites:

* **Modo Analítico (gráficas separadas de fuerza y campo):**

```bash
python -m streamlit run interfaz.py
```

* **Modo Interactivo (arrastrar cargas y puntos en tiempo real):**

```bash
python -m streamlit run simulador_interactivo.py
```

3. Se abrirá automáticamente una pestaña en tu navegador predeterminado. *(Presiona `Ctrl + C` en la terminal para detener la ejecución).*

## Instalación (Solo la primera vez)

1. Clona o descarga este repositorio y entra a la carpeta del código fuente:

```bash
cd ProyectoCargas
```

2. Instala las librerías requeridas:

```bash
python -m pip install -r requerimientos.txt
```

3. Inicia cualquiera de los modos usando los comandos de ejecución rápida:

```bash
python -m streamlit run interfaz.py
```

```bash
python -m streamlit run simulador_interactivo.py
```
