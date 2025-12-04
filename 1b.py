def main():
    contador = 50
    res = 0
    contador_new = contador    
    while True:
        rotacion = input()
        if rotacion == "":
            break
        letra = rotacion[0]
        valor = int(rotacion[1:])
        if letra == "L":
            contador_new = contador - valor
        elif letra == "R":
            contador_new = contador + valor
        if contador <= contador_new:
            intervalo = range(contador+1, contador_new+1)
        else: 
            intervalo = range(contador_new, contador)
        for num in intervalo: 
            if num % 100 == 0:
                res = res + 1
        contador = contador_new
    print(res)
    return 0
            
main()