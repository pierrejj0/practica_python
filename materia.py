import json
delegados = [
    {"Nombre": "Jhoan Cevallos", "Materia": "Arquitectura de Software"},
    {"Nombre": "Jordy Abedano", "Materia": "Sistemas Operativos"}, 
]

with open("delegados.json", "w") as archivo_delegados:
    json.dump(delegados, archivo_delegados)
    
print("Inventario completo guardado!")