class Celular:
    
    
    def __init__(self, marca_elegida, color_elegido):
        self.marca = marca_elegida
        self.color = color_elegido
        self.bateria = 100
    
    def usar_app(self):
        self.bateria -= 10
        print("Usando app... mi bateria bajo a:", self.bateria, "%")
        
mi_telefono = Celular("Samsung", "Verde Agua")
print("Mi celular es de la marca", mi_telefono.marca, "color", mi_telefono.color)
mi_telefono.usar_app()
