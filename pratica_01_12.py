# Criar um programa que solicite o CPF de um cliente e 
# verifica se ele está no formato correto.
# O formato esperado do CPF é: três blocos de 3 dígitos separados por pontos (.), 
# seguidos por um bloco de 2 dígitos separados por um traço (-).
import re

def validar_cpf(cpf):
    padrao = r'^\d{3}\.\d{3}\.\d{3}-\d{2}$'
    return re.match(padrao, cpf) is not None

cpf = input("Digite o CPF (formato: xxx.xxx.xxx-xx): ")
if validar_cpf(cpf):
    print("CPF válido.")
else:
    print("CPF inválido.")
    print("O CPF deve estar no formato xxx.xxx.xxx-xx.")
