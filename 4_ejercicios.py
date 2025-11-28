matriz = [ [10, 15, 20], [3, 7, 14] ]


cantantes = [
   {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
   {"nombre": "Chayanne", "pais": "Puerto Rico"}
]


ciudades = {
   "México": ["Ciudad de México", "Guadalajara", "Cancún"],
   "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}


coordenadas = [
   {"latitud": 8.2588997, "longitud": -84.9399704}
]

# 1. Actualizar valores en diccionarios y listas
# Cambia el valor 3 en matriz por 6.
matriz[1][0] = 6
# print(matriz) # Descomentar para verificar

# Cambia el nombre del primer cantante por "Enrique Martin Morales".
cantantes[0]["nombre"] = "Enrique Martin Morales"
# print(cantantes) # Descomentar para verificar

# En el diccionario ciudades, reemplaza "Cancún" por "Monterrey".
ciudades["México"][2] = "Monterrey"
# print(ciudades) # Descomentar para verificar

# En la lista coordenadas, cambia el valor de "latitud" por 9.9355431.
coordenadas[0]["latitud"] = 9.9355431
# print(coordenadas) # Descomentar para verificar

# ---
# 2. Recorrer una lista de diccionarios (Incluye BONUS: formato nombre - [Nombre], pais - [País])
for cantante in cantantes:
    print(f"nombre - {cantante['nombre']}, pais - {cantante['pais']}")


# ---
# 3. Obtener valores específicos desde una lista de diccionarios
# Imprime todos los valores correspondientes a la clave "nombre".
cantante_nombres = [cantante["nombre"] for cantante in cantantes]
print(cantante_nombres)

# Imprime todos los valores correspondientes a la clave "pais".
cantante_paises = [cantante["pais"] for cantante in cantantes]
print(cantante_paises)

# ---
# 4. Recorrer un diccionario con listas como valores
costa_rica = {
   "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
   "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

# Realiza un recorrido del diccionario que imprima lo solicitado:
# - La cantidad de elementos en cada lista seguida del nombre de la clave en mayúsculas.
# - Cada elemento de la lista correspondiente, en líneas separadas.
for clave, lista in costa_rica.items():
    print(f"{len(lista)} - {clave.upper()}")
    for elemento in lista:
        print(elemento)


        