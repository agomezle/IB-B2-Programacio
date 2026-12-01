# ===============================================================
# LLISTES 2D EN PYTHON
# ===============================================================

# ---------------------------------------------------------------
# 1. DECLARACIÓ
# ---------------------------------------------------------------
# Llista 2D de 3 files i 3 columnes inicialitzada amb 0
# El 3 de [0] * 3 és el nombre de columnes i el 3 de range(3) el nombre de files
numbers = [[0] * 3 for i in range(3)]
print("Llista 2D inicial:")
for fila in numbers:
    print(fila)

# Accedir a un element concret: llista[fila][columna]
numbers[0][2] = 7   # primera fila, tercera columna
print("\nDesprés de assignar numbers[0][2] = 7:")
for fila in numbers:
    print(fila)
print("Valor de numbers[0][2]:", numbers[0][2])

# ERROR COMÚ: no facis servir [[0] * 3] * 3
# Les tres files serien la mateixa llista repetida
incorrecta = [[0] * 3] * 3
incorrecta[0][0] = 99   # només volem canviar la primera fila...
print("\nForma INCORRECTA ([[0] * 3] * 3), s'han modificat totes les files:")
for fila in incorrecta:
    print(fila)

correcta = [[0] * 3 for i in range(3)]
correcta[0][0] = 99
print("\nForma CORRECTA (amb for ... in range), només canvia la primera fila:")
for fila in correcta:
    print(fila)

# ---------------------------------------------------------------
# 2. RECORRER UNA LLISTA 2D
# ---------------------------------------------------------------
# Calen dos bucles: un per a les files (i) i un altre per a les columnes (j)
print("\n--- Omplir la llista 3x3 ---")
numbers = [[0] * 3 for i in range(3)]

# Omplir la llista demanant els valors a l'usuari
for i in range(3): # recórrer files
    for j in range(3): # recórrer columnes
        value = int(input("Introdueix un número: "))
        numbers[i][j] = value

# Mostrar els valors emmagatzemats
print("\nValors emmagatzemats:")
for i in range(3):
    for j in range(3):
        print(numbers[i][j], end=" ")
    print()   # salt de línia en acabar cada fila, així ho visualitzem millor

# ---------------------------------------------------------------
# 3. LLISTES AMB DIFERENT NOMBRE DE FILES I COLUMNES
# ---------------------------------------------------------------
# Exemple: 2 files i 3 columnes
print("\n--- Omplir la llista 2x3 ---")
numbers = [[0] * 3 for i in range(2)]

for i in range(2):          # 2 files
    for j in range(3):      # 3 columnes
        numbers[i][j] = int(input("Introdueix un número: "))

print("\nLlista 2D (2 files x 3 columnes):")
for i in range(2):
    for j in range(3):
        print(numbers[i][j], end=" ")
    print()

# Recorda: el primer índex són les files i el segon les columnes.
# numbers[2][0] donaria IndexError perquè només hi ha 2 files (índexs 0 i 1).