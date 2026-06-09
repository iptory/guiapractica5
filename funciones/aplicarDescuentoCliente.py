def aplicar_descuento_cliente(monto_actual, tipo_cliente):
    if tipo_cliente == "frecuente" or tipo_cliente == "Frecuente":
        descuento = monto_actual * 0.10
        monto_final = monto_actual - descuento
    elif tipo_cliente == "estudiante" or tipo_cliente == "Estudiante":
        descuento = monto_actual * 0.10
        monto_final = monto_actual - descuento
    elif tipo_cliente == "particular" or tipo_cliente == "Particular":
        monto_final = monto_actual
    return monto_final