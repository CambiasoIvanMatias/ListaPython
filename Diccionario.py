def contar_valores(datos):
    total = 0
    for i in datos.values():
        total += len(i)
    return total


def maximo(datos):
    max_len = -1
    clave_max = None
    for clave, lista in datos.items():
        if len(lista) > max_len:
            max_len = len(lista)
            clave_max = clave
    return max_len, clave_max


   

        

if __name__ == '__main__':
    # Ejemplo de diccionario
    datos = {
        "grupo1": ["Ana", "Luis", "Pedro"],
        "grupo2": ["Maria", "Juan"],
        "grupo3": ["Sofia", "Carlos", "Lucia", "Miguel"],
    }
    
    resultado = contar_valores(datos)
    print(f"Total de valores: {resultado}")
    maxi,clave=maximo(datos)
    print(f"el maximo de los datos es: {maxi} y pertenece a: {clave}")
    
    
    

"""
 datos es un diccionario que tiene una clave (que no se puede repetir) y que tiene asociado una lista con elementos.
 El método contar_valores cuenta la cantidad de elmenetos que hay en las listas 
"""
