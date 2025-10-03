import os 
os.system("cls")

#Função com passagem de parâmetros 
# Criando uma função
def saudacao(nome, idade): 
    print(f"Olá, {nome}! Bem-vindo(a)!")
    print(f"Sua idade é {idade} anos.")
    print(f"seu peso é {peso} kilos ")
    print(f"sua altura é {altura} metros")

print("Solicitando dados.")
nome = input("Digite seu nome:")
idade = int(input("Digite sua idade."))
peso = float(input("Digite seu peso"))
altura = float(input("Digite sua altura"))


# Chamando a função.
saudacao(nome, idade,altura,peso)




