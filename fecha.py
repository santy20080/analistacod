
from datetime import datetime, timedelta

def incrementar_dia(fecha):

    fecha_obj = datetime.strptime(fecha, '%Y-%m-%d')
    

    fecha_incrementada = fecha_obj + timedelta(days=1)
    
  
    return fecha_incrementada.strftime('%Y-%m-%d')


fecha = input("Ingresa una fecha (YYYY-MM-DD) para incrementar un día: ")


fecha_nueva = incrementar_dia(fecha)
print(f"La fecha incrementada es: {fecha_nueva}")
print("archivo modificado en local")
print("modificacion en el GitHub")
