# Um sistema estatístico precisa contar quantos números foram digitados durante uma pesquisa. 

#Desenvolva um programa utilizando while.


contador = 1 
 
numero = int (input("Digite um número: "))

print ("Deseja continuar digitando números? ")
print ("1 - Sim ")
print ("2 - Não ")

 
resposta = int (input("Digite o número correspodente a sua resposta: "))

while True: 
    contador= contador+1
    numero = int (input("Digite um número: "))
     
    print ("Deseja continuar digitando números? ")
    print ("1 - Sim ")
    print ("2 - Não ")

 
    resposta = int (input("Digite o número correspodente a sua resposta: "))
     
     
    if resposta == 2:
         break 
print("A quantidade números que foi digitada é: ", contador)

