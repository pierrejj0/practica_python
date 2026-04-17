def resta(a, b):
    print(a-b)
    
def suma(a, b):
    print(a+b)
    
def ejecutar_operacion(operacion, a, b):
    print("Antes de ejecutar la operación")
    operacion(a, b)
        
mi_operacion = resta
ejecutar_operacion(suma, 70, 60)