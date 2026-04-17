#El return escupe el resultado hacia afuera 
# de la función para que puedas guardarlo 
# en una variable y usarlo después.

def hacer_jugo(fruta, liquido):
    mezcla = fruta + " con " + liquido
    return mezcla

mi_vaso = hacer_jugo("Mora", "Agua")

print("Me voy a tomar un jugo de", mi_vaso)