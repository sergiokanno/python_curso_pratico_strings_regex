# crie um programa que receba um texto com uma descrição 
# e exiba uma mensagem com o número encontrado

texto = input("Digite um texto com uma descrição: ")
numeros = [int(s) for s in texto.split() if s.isdigit()]
if numeros:
    print(f"Número encontrado: {numeros[0]}")
else:
    print("Nenhum número encontrado.")
