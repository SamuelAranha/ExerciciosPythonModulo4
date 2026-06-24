#Uma pesquisa está coletando números dos participantes e deve continuar recebendo dados até que o valor 0 seja informado. 

#Desenvolva um programa que leia números até a condição de parada.


numero = int(input("Digite um número: "))

while numero != 0:
    numero = int(input("Digite outro número: "))
    
print("Você digitou zero! Operação encerrada! ")