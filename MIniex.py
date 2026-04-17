def evaluar_estudiante(nombre, calificacion):
    
    def verificar_aprobacion(nota):
        if nota >= 7:
            return "Aprobado"
        else:
            return "Reprobado"
    estado = verificar_aprobacion(calificacion)
    print(nombre, "está", estado)
evaluar_estudiante("Carlos", 9)