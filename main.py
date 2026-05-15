palavra = input("Digite uma palavra: ")

pilha = []

for letra in palavra:
    pilha.append(letra)

invertida = ""

while len(pilha) > 0:
    invertida += pilha.pop()

print(invertida)


expressao = input("Digite a expressão: ")

pilha = []
balanceado = True

for caractere in expressao:

    if caractere == "(":
        pilha.append(caractere)

    elif caractere == ")":

        if len(pilha) == 0:
            balanceado = False
            break

        pilha.pop()

if len(pilha) != 0:
    balanceado = False

if balanceado:
    print("Válido")
else:
    print("Inválido")