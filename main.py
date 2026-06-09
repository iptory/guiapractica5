from funciones.aplicarDescuentoCliente import *
from funciones.calcularImpuesto import *
from funciones.calcularRecargoHardware import *
from funciones.calcularServicio import *
from funciones.mostrarOrden import *
from funciones.validarHorario import *

dia_turno = input("Introduce el día de la semana del turno (de lunes a viernes): ")
hora_turno = int(input("Introduce la hora del turno (entre las 8 y 15 hs.): "))
servicio = input("Introduce el tipo de servicio (mantenimiento, reparación o urgencia): ")
antiguedad = int(input("Introduzca el número de años del equipo: "))
categoria = input("Introduzca la categoria (frecuente, estudiante o particular): ")

validar = validar_horario(hora_turno, dia_turno)
if validar == False:
    print("Atención cancelada: El taller se encuentra cerrado en el horario solicitado.")
else:
    costo_base = calcular_servicio(servicio)
    if costo_base == 0:
        print("Error: Servicio no reconocido")
    else:
        monto_con_recargo = calcular_recargo_hardware(costo_base, antiguedad)
        recargo_exacto = costo_base - monto_con_recargo 
        monto_con_descuento = aplicar_descuento_cliente(monto_con_recargo, categoria)
        descuento_aplicado = monto_con_recargo - monto_con_descuento
        impuesto_ambiental = calcular_impuesto(monto_con_descuento)
        total_final = monto_con_descuento + impuesto_ambiental
        mostrar_orden(servicio, costo_base, recargo_exacto, descuento_aplicado, total_final)