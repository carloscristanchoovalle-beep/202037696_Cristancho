ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000
ANGULO_MINIMO_GRADOS = 0.0
ANGULO_MAXIMO_GRADOS = 180.0


def procesar_coordenadas_servo(angulos):
    """Convierte ángulos float a enteros (truncados) y valida el rango.

    Emite una alerta si algún ángulo excede el rango físico del servo.
    """
    if not angulos:
        return []
    if (min(angulos) < ANGULO_MINIMO_GRADOS
            or max(angulos) > ANGULO_MAXIMO_GRADOS):
        print("ALERTA: ángulo fuera del rango físico del servo (0-180°)")
    return [int(angulo) for angulo in angulos]
