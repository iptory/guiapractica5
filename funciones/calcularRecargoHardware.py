def calcular_recargo_hardware(monto_base, antiguedad_equipo):
    if 3 >= antiguedad_equipo >= 0:
        return monto_base
    elif 7 >= antiguedad_equipo >= 4:
        return monto_base + 1500
    if antiguedad_equipo > 7:
        return monto_base * 0.25 + 2000