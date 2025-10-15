# Criar um programa que solicita um texto e uma letra inicial e
# retorna todas as palavras do texto que começam com essa letra
# (ignorando maiúsculas e minúsculas).
# Exemplo:
# Texto: "A aranha arranha a jarra"
# Letra inicial: "a"
# Saída: ["A", "aranha", "arranha", "a"]

def palavras_com_letra_inicial(texto, letra_inicial):
    palavras = texto.split()
    letra_inicial = letra_inicial.lower()
    resultado = [palavra for palavra in palavras if palavra.lower().startswith(letra_inicial)]
    return resultado

def main():
    texto = input("Digite um texto: ")
    letra_inicial = input("Digite a letra inicial: ")
    palavras_encontradas = palavras_com_letra_inicial(texto, letra_inicial)
    print("Palavras que começam com a letra '{}': {}".format(letra_inicial, palavras_encontradas))
    print("Total de palavras encontradas: {}".format(len(palavras_encontradas)))

main()
