#Uma aplicação possui um menu principal que deve permanecer em execução até que o usuário escolha a opção de sair. 

#Desenvolva um programa utilizando while. 

print ("Qual personagem você quer conhecer? ")
print ("1 - Luffy ")
print ("2 - Barba Negra ")
print ("3 - Buggy ")
print ("4 - Shanks ")
print ("5 - Quero sair! ")

resposta = int(input("Digite o número correspondente: "))

while resposta!=5:
    match resposta:
        case 1:
            print(" ")
            print ("Monkey D. Luffy (Chapéu de palha)")
            print(" ")
            print ("Monkey D. Luffy é o capitão dos Piratas do Chapéu de Palha, um aventureiro que sonha em encontrar o One Piece e se tornar o Rei dos Piratas. Após inúmeras conquistas no Novo Mundo, ele foi reconhecido como um dos Quatro Imperadores (Yonkou), os piratas mais influentes e poderosos do mundo valendo 3.000.000.000 de berries.")
            break
        case 2:
            print ("Marshall D. Teach (Barba Negra)")
            print(" ")
            print ("Marshall D. Teach, conhecido como Barba Negra, é o capitão dos Piratas do Barba Negra e um dos antagonistas mais perigosos de One Piece.Ambicioso e calculista, ele ascendeu ao posto de Yonkou após conquistar enorme poder e influência, sendo uma das maiores ameaças na disputa pelo One Piece.")
            break
        case 3:
            print ("Buggy (O palhaço)")
            print (" ")
            print (" Buggy é o capitão dos Piratas Buggy e um ex-aprendiz da tripulação do Rei dos Piratas, Gol D. Roger.Apesar de sua força ser frequentemente superestimada por sorte e mal-entendidos, ele alcançou o título de Yonkou e se tornou uma das figuras mais influentes do mundo através da organização Cross Guild.")
            break
        case 4:
            print ("Shanks (O ruivo) ")
            print(" ")
            print(" Shanks, conhecido como Shanks, o Ruivo, é o capitão dos Piratas do Ruivo e um dos Quatro Imperadores (Yonkou) que dominam o Novo Mundo.Respeitado por sua imensa força, liderança e influência, ele foi a inspiração que levou Luffy a seguir o caminho dos piratas e buscar o One Piece. ")
            break
        case 5:
            break
        case _:
            print("Número inválido, digite novamente: " )
            resposta = int(input("Digite o número correspondente: "))
            