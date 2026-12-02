import numpy as np

# Constante de Coulomb en N·m^2/C^2
K = 8.99e9

def calcular_fuerzas(cargas, indice_objetivo):
    """
    cargas: lista de diccionarios [{'q': valor_en_C, 'pos': np.array([x, y])}, ...]
    indice_objetivo: índice de la carga sobre la que calculamos la fuerza
    """
    carga_obj = cargas[indice_objetivo]
    q_obj = carga_obj['q']
    r_obj = carga_obj['pos']
    
    fuerzas_individuales = []
    fuerza_neta = np.array([0.0, 0.0])
    
    for i, otra in enumerate(cargas):
        # Evitar calcular la fuerza de una carga sobre sí misma
        if i == indice_objetivo:
            continue
            
        q_otra = otra['q']
        r_otra = otra['pos']
        
        # Vector que va DESDE la otra carga HACIA la carga objetivo
        vector_r = r_obj - r_otra
        distancia = np.linalg.norm(vector_r)  # Magnitud r = sqrt(dx^2 + dy^2)
        
        # Ley de Coulomb vectorial: F = k * q1 * q2 / r^3 * vector_r
        # El signo del producto (q_obj * q_otra) define automáticamente atracción o repulsión
        f_vec = K * (q_obj * q_otra) / (distancia ** 3) * vector_r
        f_mag = np.linalg.norm(f_vec)
        
        fuerzas_individuales.append({
            'desde_carga': i + 1,
            'distancia': distancia,
            'vector': f_vec,
            'magnitud': f_mag
        })
        
        # Principio de superposición: suma vectorial
        fuerza_neta += f_vec
        
    magnitud_neta = np.linalg.norm(fuerza_neta)
    # Ángulo en grados respecto al eje +x (-180° a 180°)
    angulo_neto = np.degrees(np.arctan2(fuerza_neta[1], fuerza_neta[0])) if magnitud_neta > 0 else 0.0
    
    return fuerzas_individuales, fuerza_neta, magnitud_neta, angulo_neto


def calcular_campo_en_punto(cargas, punto):
    """
    Calcula el campo eléctrico total E en un punto [x, y] dado.
    """
    campo_total = np.array([0.0, 0.0])
    
    for carga in cargas:
        q = carga['q']
        r_carga = carga['pos']
        
        # Vector desde la carga hacia el punto de evaluación
        vector_r = punto - r_carga
        distancia = np.linalg.norm(vector_r)
        
        # E = k * q / r^3 * vector_r
        e_vec = K * q / (distancia ** 3) * vector_r
        campo_total += e_vec
        
    magnitud_e = np.linalg.norm(campo_total)
    angulo_e = np.degrees(np.arctan2(campo_total[1], campo_total[0])) if magnitud_e > 0 else 0.0
    
    return campo_total, magnitud_e, angulo_e