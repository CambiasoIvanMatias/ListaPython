
def remove_duplicates(nums):
    seen = set()
    result = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result

if __name__ == '__main__':
    # Leer cantidad de elementos
    n = int(input("Ingrese la cantidad de elementos: ").strip())
    
    # Leer la lista de enteros
    nums = list(map(int, input("Ingrese los números separados por espacio: ").strip().split()))
    
    # Validar que la cantidad coincide
    if len(nums) != n:
        print("Error: la cantidad de números no coincide con n")
    else:
        # Llamar a la función y mostrar resultado
        result = remove_duplicates(nums)
        print("Lista sin duplicados:", ' '.join(map(str, result)))
