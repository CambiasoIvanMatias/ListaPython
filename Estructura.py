def suma(a,b):
    resultado=a+b
    return resultado

def iteracionsuma():

    total=0
    for i in range(5):
        print(f"total")
        print(f"valor de {i}")
        total+=i
    return total





if __name__ == '__main__':
    a=int(input("Ingresar primer número: "))
    b=int(input("Ingresar segundo número: "))
    
    resultadodesuma=suma(a,b)

    if(resultadodesuma>10 and resultadodesuma<20):
        print("El resutlaod de la suma es mayor a 10" )
    elif(resultadodesuma>20):
        print("El resutlaod de la suma es mayor a 20" )
    else:
        print("El resutlaod de la suma es menor a 10" )

    print(f"El resultado de la suma es: {resultadodesuma}")

    resuiteracion=iteracionsuma()
    print(f"El resultado de la suma con el for es:  {resuiteracion}")

