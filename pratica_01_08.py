# Escreva um programa que peça ao usuário uma URL e 
# informe se ela é válida ou inválida?
import re

def validar_url(url):
    padrao = re.compile(
        r'^(https?://)?(www\.)?([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,6}(/[a-zA-Z0-9-./?%&=]*)?$'
    )
    return padrao.match(url) is not None

url = input("Digite uma URL: ")
if validar_url(url):
    print("A URL é válida.")
else:
    print("A URL é inválida.")
