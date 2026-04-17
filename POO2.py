class Estudiante:
    def __init__(self, nombre_estudiante):
        self.nombre = nombre_estudiante
        self.energia = 100
    
    def estudiar(self):
        self.energia -=20
        print("Estudiando... energia actual:", self.energia)
        
presidente = Estudiante("Jean")
presidente.estudiar()
        