def mostrar_orden(concepto_servicio, monto_base, recargo_antiguedad, descuento, importe_total):
    print("--- ORDEN DE SERVICIO TÉCNICO ---")
    print("Servicio a Realizar: " + str(concepto_servicio))
    print("Costo Base: $" + str(monto_base))
    print("Recargo por Complejidad: $" + str(recargo_antiguedad))
    print("Descuento Aplicado: -$" + str(descuento))
    print("----------------------")
    print("Total Neto a Abonar: $" + str(importe_total))
