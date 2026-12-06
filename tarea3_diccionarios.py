import time

print("carlos alberto cristancho ovalle")
print("grupo 2204")
print("ingenieria electronica")
print("Escenario 4, Analizador de Redes Eléctricas Trifásicas "
      "(Sensor de Potencia Eastron SDM630)")

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

nombres = {"voltaje l1": "0x00", "corriente l1": "0x06", "frecuencia": "0x46"}

seguir = "s"

while seguir == "s":
    intentos = 0
    encontrado = False

    while intentos < 3 and not encontrado:
        entrada = input("Ingrese la direccion o el nombre del registro: ")
        entrada = entrada.strip().lower()
        clave = nombres.get(entrada, entrada)
        registro = power_sdm.get(clave)

        if registro is not None:
            print("Registro encontrado:", clave)
            print("Fase:", registro.get("phase"))
            print("Formato:", registro.get("data_format"))
            print("Umbral de alarma:", registro.get("alarm_threshold"))
            encontrado = True
        else:
            print("Registro no encontrado")
            intentos += 1

    if not encontrado:
        print("Maximo de intentos alcanzado")

    seguir = input("Desea consultar otro registro? (s/n): ")
    seguir = seguir.strip().lower()

print("Programa finalizado")
