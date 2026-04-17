def megafono(funcion_original):
    
    def envoltura():
        print("--ATENCION COMPANEROS---")
        funcion_original()
        print("--GRACIAS POR SU ATENCION---\n")
    return envoltura

@megafono
def informar_examen():
    print("El examen de Programacion Orientada a Objetos se realizara el proximo lunes a las 10:00 AM.")

informar_examen()