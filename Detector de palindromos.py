def es_palindromo(texto):
    texto = texto.lower().replace(" ", "")
    return texto == texto[::-1]

palabra = input("Detector de palindromos, te dire si es uno: ")

if es_palindromo(palabra):
    print("Es un palíndromo")
else:
    print("No es un palíndromo")
