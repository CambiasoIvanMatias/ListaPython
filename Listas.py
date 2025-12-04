def agregarelemento(lista):
    a=input("Añadir animal: ")
    lista.append(a)

    for i in lista:
        print(f"Animal: {i} ")

def eliminar_elemento(lista):
    a = input("Escribir palabra a eliminar: ")
    
    # Verificamos si existe antes de intentar borrarlo para evitar errores
    if a in lista:
        lista.remove(a)
        print(f"'{a}' ha sido eliminado.")
    else:
        print("Esa palabra no está en la lista.")

    print("Lista actual:", lista)

def agregarIndice(lista):
    indice=int(input("Escribir la posicion donde se quiere añadir la palabra: "))
    a = input("Escribir palabra a agregar: ")
 
    lista.insert(indice,a)

    for i in lista:
        print(f"Elemento: {i}")

def contarelementos(lista):
    cantidad=len(lista)
    return cantidad

def listaSinRepeticiones():
    lista=[1,2,3,5,1,2,6]
    nueva=[]
    conjunto=set(lista)

    """Tengo una lista con repetidos. La manera más sencilla de eliminarlos es pasar todos los elementos a un SET pasando por parametro la lista. Esta estructura no permite elementos repetidos.
    Luego itero sobre el conjunto y agrego todos los elementos que tiene a una lista nueva inicializada de manera vacia (lista nueva)
    """

    for i in conjunto:
        nueva.append(i)

    #ESTO PERMITE IMPRIMIR LA LISTA DE MANERA MÁS SENCILLA
    #Hay que poner que es tipo lista, usar funcion map, el INT hace referencia al tipo de dato que tiene la lista y nueva es el nombre de la lista
    #muestra=list(map(int,nueva))
    #COMO TE MUESTRA LA LISTA ENTERA: [1, 2, 3, 5, 6]

    #MANERA MÁS SENCILLA DE HACERLO:
    print(nueva)
    #RESULTADO: 
    #[1, 2, 3, 5, 6]

def sumaLista():
    lista=[10,20,50,100]

    total=0
    for i in lista:
        total+=i

    #EL TOTAL % 2 ==0 quiere decir que si dividimos ese número por dos y el resto es ==0
    
    if(total>100 and total % 2 ==0 and total<=150):
        print("El número es mayor a 100, menor o igual a 150 y es divisible por 2")
    elif(total>150 and total<200):
        print("El número es mayor a 150 y menor a 200")
    else:
        print("El número es mayor a 200 o menor a 100")

def dividirfrase():
    frase="Hola que tal, Buenos días"

    #El split()método divide una cadena en una lista.
    division=frase.split()

    #OBTENEMOS LA PALABRA MÁS LARGA DE LA FRASE
    total=0
    palabra=None
    for i in division:
        if(len(i)>total):
            total=len(i)
            palabra=i

    return total,palabra

def diccionario():
        diccionario={
            "Bananas":4,
            "Manzanas":5,
            "Peras":10,
            "Naranjas":2
        }

        #Obtenes solo las claves del diccionario
        Claves=diccionario.keys()

        #Obtenes la cantidad de claves del diccionario
        cantidadClaves=len(diccionario)
        print(cantidadClaves)

        #Se obtiene la clave que tenga mayor valor
        #Se pasa en max el nombre del diccionario y en la parte del key se pone key=nombrediccionario.get
        #El get obtiene el valor de una clave
        clave_maxima = max(diccionario, key=diccionario.get)
        valor_maximo = diccionario[clave_maxima]
        print(f"La clave con el valor máximo es {clave_maxima} con un valor de {valor_maximo}")





        




if __name__=="__main__":
    lista=["pato","gato","perro"]

    opcion=int(input("Seleccionar opcion: "))

    while opcion!=0:
        try:
            if(opcion==1):
                agregarelemento(lista)
            elif(opcion==2):
                eliminar_elemento(lista)
            elif(opcion==3):
                agregarIndice(lista)
            elif(opcion==4):
                cantidad=contarelementos(lista)
                print("La cantidad de elementos es de: ", cantidad)
            elif(opcion==5):
                listaSinRepeticiones()
            elif(opcion==6):
                sumaLista()
            elif(opcion==7):
                total,frase=dividirfrase()
                print(f"La palabra más larga es {frase} y tiene una longitud de {total}")
            elif(opcion==8):
                diccionario()
                
            opcion=int(input("Seleccionar Opción: "))
        except ValueError:
            print("Por favor, ingresa un número válido.")
            opcion=int(input("Seleccionar Opción: "))
    

"""
Pongo el código principal dentro de un try por si se ingresa un dato inválido. Si es así se pasa por Except ValueError y muestra el mensaje de error"""




  
 