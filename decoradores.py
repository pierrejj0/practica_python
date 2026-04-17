#un Decorador es exactamente: una función "estación" que envuelve 
# a otra función para agregarle acciones antes o después, sin 
# necesidad de tocar ni modificar el código de la función original.

def estacion_de_acabado(funcion_original):
    
    def envoltura():
        print("->[Paso Extra]: Lijando la madera...")
        
        funcion_original()
        
        print("-[Paso Extra]: Aplicando barniz brillante.\n")
        
    return envoltura

@estacion_de_acabado
def hacer_silla():
    print("Armando la silla de roble.")
    
@estacion_de_acabado
def hacer_mesa():
    print("Armando la mesa de centro.")
    
hacer_silla()
hacer_mesa()