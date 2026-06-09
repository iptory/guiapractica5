def validar_horario(hora_solicitada, dia_semana):
    if dia_semana == "Lunes" or dia_semana == "lunes" or dia_semana == "martes" or dia_semana == "miércoles" or dia_semana == "jueves" or dia_semana == "viernes" or dia_semana == "Martes" or dia_semana == "Miércoles" or dia_semana == "Jueves" or dia_semana == "Viernes" and 16 > hora_solicitada > 7:
        return True
    else:
        return False
    