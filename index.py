def citeste_lista():
    text = input("Introdu numere separate prin spatiu: ")
    return [float(x) for x in text.split()]

def mediana(lista):
    lista_sortata = sorted(lista)
    n = len(lista_sortata)
    mijloc = n // 2
    
    if n % 2 == 1:
        return lista_sortata[mijloc]
    else:
        return (lista_sortata[mijloc - 1] + lista_sortata[mijloc]) / 2


numere = citeste_lista()

print(" === STATISTICI ===")
print("Numere:", numere)
print("Minim:", min(numere))
print("Maxim:", max(numere))
print("Suma:", sum(numere))
print("Media:", sum(numere)/len(numere))
print("Mediana:", mediana(numere))
print("Numar elemente:", len(numere))