def calcular_servicio(tipo_servicio):
    if tipo_servicio == "mantenimiento" or tipo_servicio == "Mantenimiento":
        costobase = 5000
    elif tipo_servicio == "reparación" or tipo_servicio == "Reparación":
        costobase = 9000
    elif tipo_servicio == "urgencia" or tipo_servicio == "Urgencia":
        costobase = 14000
    return costobase