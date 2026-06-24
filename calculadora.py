#Uma calculadora precisa somar todos os valores digitados pelo usuário até que ele decida encerrar a entrada de dados. 

#Desenvolva um programa utilizando while. 

numero = int (input("Digite um número: "))

print ("Deseja continuar? ")
print ("1 - SIM ")
print ("2 - NÃO ")
print(" ")
resposta = int (input("Digite sua resposta: "))


while resposta == 1:
    numero += numero
    print(numero)
    print(" ")
    print ("Deseja continuar? ")
    print ("1 - SIM ")
    print ("2 - NÃO ")
    print(" ")
    resposta = int (input("Digite sua resposta: "))
    
print ("Operação terminada! A soma final é: ", numero)
    