def suma_mayores_o_iguales(valor, lista):
    if not lista:
        return 0
    
    if lista[0] >= valor:
        return lista[0] + suma_mayores_o_iguales(valor, lista[1:])
    else:
        return suma_mayores_o_iguales(valor, lista[1:])


valor_ingresado = int(input("Ingrese el valor mínimo: "))

lista_numeros = []

while True:
    entrada = input("Ingrese un número (o escriba 'fin' para terminar): ")
    
    if entrada.lower() == "fin":
        break
    
    lista_numeros.append(int(entrada))

resultado = suma_mayores_o_iguales(valor_ingresado, lista_numeros)

print("La suma es:", resultado)