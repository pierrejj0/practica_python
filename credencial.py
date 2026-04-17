import json

mi_perfil = {"Tu Nombre": "Jean", "Rol": "Presidente", "universidad": "UNEMI"}

with open("credencial.json", "w") as archivo_credencial:
    
    json.dump(mi_perfil, archivo_credencial)