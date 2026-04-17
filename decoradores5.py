#cuanto le toma a una funcion completar su ejecucion
import time

def calcular_tiempo(name):
    
    def wrapper(function):
        
        def wrapper_2(*args, **kwargs):
            
            start = time.time()
            result = function(*args, **kwargs)
        
            print(f'Tiempo total para la funcion {name}: es de ', time.time() - start )
        
            return result
        
        return wrapper_2
    
    return wrapper

@calcular_tiempo('suma')
def suma(a, b):
    time.sleep(2)
    return a + b

print(suma(10, 20))