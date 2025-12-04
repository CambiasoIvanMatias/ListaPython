def sumadelista(mi_lista):
    total=0
    for i in mi_lista:
        total+=i
    return total

def sumalistawhile(mi_lista):
    total=0
    indice=-3
    while indice < len(mi_lista):
        total+=mi_lista[indice]
        indice+=1
    return total




if __name__ == "__main__":
    lista=[10,20,30,40,50]
    resultado=sumadelista(lista)
    print(f"La suma de los elementos de la lista es: {resultado}")

    resultado2=sumalistawhile(lista)
    print(f"La suma de los elementos de la lista con while es: {resultado2}")