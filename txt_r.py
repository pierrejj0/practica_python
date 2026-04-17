archivo_abierto = open("metas.txt", "r")

texto_guardado = archivo_abierto.read()
archivo_abierto.close()

print(texto_guardado)
