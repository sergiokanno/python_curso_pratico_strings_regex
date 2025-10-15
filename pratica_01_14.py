# Criar um programa que solicite o primeiro nome, sobrenome e 
# o ano de nascimento de um paciente e exiba-os separadamente.
# Exemplo entrada: “Monalisa Silva - 1994”
# Saída esperada:
# Primeiro Nome: Monalisa
# Sobrenome: Silva
# Ano de Nascimento: 1994
entrada = input("Digite o primeiro nome, sobrenome e ano de nascimento (ex: Monalisa Silva - 1994): ")
partes = entrada.split(" - ")
nome_completo = partes[0].split(" ")
primeiro_nome = nome_completo[0]
sobrenome = nome_completo[1]
ano_nascimento = partes[1]

print("Primeiro Nome:", primeiro_nome)
print("Sobrenome:", sobrenome)
print("Ano de Nascimento:", ano_nascimento)
