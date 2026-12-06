print ("carlos alberto cristancho ovalle")
print("grupo")
print("ingenieria electronica")
print("ESCENARIO 5 Auditoria corregida,Monitoreo de banco de baterias de 24V con proteccion por software")
import time
 
 
LIMITE_DESCARGA = 21.0       
LIMITE_FLOTACION = 27.5      
LIMITE_SOBRETENSION = 30.0   
 
voltios = 20.0          
chequeo_baterias = True
 
corte_baja = False       
banco_saturado = False  
corte_total = False      
 
while chequeo_baterias:
 
    if voltios > LIMITE_SOBRETENSION:
        print("PELIGRO: Sobretension extrema. Fusible abierto.")
        corte_total = True
        chequeo_baterias = False   
 
    elif voltios < LIMITE_DESCARGA:
        print("Proteccion: Desconexion de carga no prioritaria")
        corte_baja = True
        banco_saturado = False
        voltios += 1.0  
 
    elif voltios >= LIMITE_DESCARGA and voltios <= LIMITE_FLOTACION:
        print("Proteccion: Sistema en flotacion segura")
        corte_baja = False
        banco_saturado = False
        voltios += 0.2
 
    else:
        print("Proteccion: Disipador termico activado")
        banco_saturado = True
        voltios -= 1.5
 
 
    print("   voltios =", round(voltios, 1),
          "| corte_baja =", corte_baja,
          "| banco_saturado =", banco_saturado)
 
    
    time.sleep(1)
 
print("\nPrograma terminado. corte_total =", corte_total)
