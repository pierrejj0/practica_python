#a(b)-> c

def my_custome_decorator(funcion_b):
    
    def wrapper(*args, **kwargs):
        return funcion_b(*args, **kwargs)
    
    return wrapper 

@my_custome_decorator
def saludar():
    print("Hola, desde una funcion")

@my_custome_decorator
def suma(a,b):
    return a + b

print(suma(178 , 90))