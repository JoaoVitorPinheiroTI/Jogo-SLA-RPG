from monstros import Inimigo
import random
from personagem import Personagem


def batalha(personagem, monstros):
    print(f'\n você encontro {monstros.nome}')
    while personagem.esta_vivo and monstros.esta_vivo:
       
        escolha_combate = int (input ('escolha 1-Atacar \n 2-Fugir:'))
        if escolha_combate == 1 :
            print(f'Você encontrou um {monstros.nome}')
            personagem.atacar(monstros)
            if monstros.esta_vivo:
               monstros.atacar(personagem)
            
         
        if escolha_combate == 2 :
             dado = random.randint(1,6)
             if dado <=3 :
                if monstros.esta_vivo:
                    monstros.atacar(personagem)
                if personagem.vida <=5 :
                    print('você morreu KKKKK')
                    return

             if dado >3 :
                print (f'Você escapou do Inimigo')
                return
   
def Movimento(personagem):
    while personagem.esta_vivo:
        print("Para qual caminho deseja seguir")
        caminho = int (input (f"Escolha sabiamente {personagem.nome}  \n 1: para Frente \n\n 2: para Diereita \n\n 3: para Esquerda \n "))

        if caminho == "1" or "2" or "3":
            dado = random.randint(1,20)
            if dado <10:
                batalha(personagem, Inimigo.Goblin())
            elif dado <=19:
                combate = str(input(f"Grande Heroi {personagem.nome} Você deseja batalhar?\n SIM \n NAO"))
                if combate == "SIM":
                    batalha

                if combate == "NAO":
                    continue
            else :
                personagem.xp +=100
            
        