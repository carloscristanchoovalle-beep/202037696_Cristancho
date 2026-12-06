angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000
def procesar_coordenadas_servo():
    angulos_enteros = []
    for angulo in angulos_eje_robot:
        cadena_texto = str(angulo)
        parte_entera = cadena_texto.split('.')[0]
        valor_final = int(parte_entera)
        angulos_enteros.append(valor_final)
    return angulos_enteros
