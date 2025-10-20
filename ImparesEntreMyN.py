def imprimirImparesEntreMyN(m, n):
    if type(m) != int:
        raise Exception("m debe ser entero positivo.")
    if type(n) != int or n <= m:
        raise Exception("n debe ser entero mayor que m.")
    
    # Ajusta los límites para empezar y terminar en números impares
    m = m + 1 if m % 2 == 0 else m
    n = n - 1 if n % 2 == 0 else n

    imprimirImparesEntreMyNAux(m, n)


def imprimirImparesEntreMyNAux(m, n):
    if m > n:
        print()
        return
    print(m, end=" ")
    imprimirImparesEntreMyNAux(m + 2, n)


# Ejemplo de ejecución
imprimirImparesEntreMyN(2, 15)
