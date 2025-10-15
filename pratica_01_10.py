# Criar um programa que solicite um texto, a palavra que será substituída e a nova palavra. 
# O programa deve exibir o texto com as alterações aplicadas.
import re

texto = input("Digite o texto a ser revisado: ")  
palavra_antiga = input("Qual palavra deseja substituir? ")  
palavra_nova = input("Qual a nova palavra? ")  

nova_frase = re.sub(rf'\b{palavra_antiga}\b', palavra_nova, texto)
print(nova_frase)
# \b indica que a palavra deve ser completa, ou seja, não substituirá partes de outras palavras.
# Exemplo: substituir "car" não substituirá "carro" ou "cartão".
# O 'r' antes da string indica que é uma raw string, ou seja, caracteres especiais são tratados literalmente.
# O 'f' antes da string indica que é uma f-string, permitindo a interpolação de variáveis diretamente na string.
# A combinação rf permite usar ambas as funcionalidades.
# A função re.sub() é usada para substituir todas as ocorrências da palavra antiga pela nova no texto.
