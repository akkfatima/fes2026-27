# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("Barcelona", "Madrid", "Granada", "Cantabria", "València")
print("Segona ciutat:", ciutats[1])
print("Penúltima ciutat:", ciutats[-2])

print()
print("----------------------------")

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

numeros = (1, 2, 3, 4, 3, 5, 3, 6)
comptador = numeros.count(3)
print(f"El número 3 apareix {comptador} vegades a la tupla.")


print()
print("----------------------------")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

def ordenar(tupla):
    return tuple(sorted(tupla)) 

numeros_desordenats = (8,5,2,1,9,10,3)
numeros_ordenats = ordenar(numeros_desordenats)

print("Tupla original:", numeros_desordenats)
print("Tupla ordenada:", numeros_ordenats)
