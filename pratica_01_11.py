# Criar um programa que solicite um nome ao usuário e verifique se ele atende às regras abaixo.
# O padrão esperado é que os nomes comecem com uma letra maiúscula e 
# contenham apenas letras (sem números ou caracteres especiais).
import re

def verificar_nome(nome):
    padrao = r'^[A-Z][a-zA-Z]*$'
    if re.match(padrao, nome):
        return True
    return False

nome_usuario = input("Digite seu nome: ")
if verificar_nome(nome_usuario):
    print("Nome válido.")
else:
    print("Nome inválido.")
