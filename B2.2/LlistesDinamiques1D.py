# Llistes dinàmiques en Python

grades = []   # llista buida
print("Llista inicial:", grades)

# Intentar assignar a un índex d'una llista buida produeix un error, ja que l'índex encara no existeix.
try:
    grades[0] = 75
except IndexError as e:
    print("IndexError:", e)

# append(): afegeix un element al final
grades.append(75)
grades.append(80)
grades.append(90)
print("Després d'append:", grades)

# insert(índex, valor): insereix un element en una posició concreta
grades.insert(0, 64)
print("Després d'insert(0, 64):", grades)

# remove(valor): elimina la primera aparició del valor
grades.remove(75)
print("Després de remove(75):", grades)

# pop(índex): elimina l'element de l'índex indicat
grades.pop(0)
print("Després de pop(0):", grades)

# pop(): elimina l'últim element
grades.pop()
print("Després de pop():", grades)

# len(): mida de la llista
print("Mida de la llista:", len(grades))

# Les llistes dinàmiques poden tenir valors duplicats
grades.append(80)
grades.append(80)
print("Amb duplicats:", grades)

# Recórrer amb for i range(len(...)): i és l'índex
print("\nRecorregut amb índexs:")
for i in range(len(grades)):
    print(grades[i])

# Recórrer directament: i és un element de la llista (valor, no posició)
print("\nRecorregut directe:")
for i in grades:
    print(i)

# clear(): buida la llista
grades.clear()
print("\nDesprés de clear():", grades, "-> mida:", len(grades))