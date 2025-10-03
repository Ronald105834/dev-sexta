import os
os.system("cls")

soma = 0

#Função com passagem de parãmetros.
#Criando uma função.
def tabuada(numero): 
    for i in range(1,11): 
        print(f"{numero} x {i} = {numero * i}")

print("Solicitando dadois.")
numero = int(input("Digite um numero: "))


#Chamandop a função.
print("\nExibindop resultados")
somar(numero)