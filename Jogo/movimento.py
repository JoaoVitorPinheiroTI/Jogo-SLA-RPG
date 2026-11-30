from monstros import Inimigo
import random
from personagem import Personagem


def Batalha(personagem, monstro):
    print(f'\n você encontro {monstro.nome}')
    while personagem.esta_vivo() and monstro.esta_vivo():
       
        escolha_combate = int (input ('escolha 1-Atacar \n 2-atacar:'))
        if escolha_combate == 1 :
            print(f'Você encontrou um {monstro.nome}')
            personagem.atacar(monstro)
            if monstro.esta_vivo():
               monstro.atacar(personagem)
            
         
        if escolha_combate == 2 :
             dado = random.randint(1,6)
             if dado <=3 :
                if monstro.esta_vivo():
                    monstro.atacar(personagem)
                if personagem.vida <=5 :
                    print('você morreu KKKKK')
                    return

             if dado >3 :
                print (f'Você escapou do Inimigo')
                return 
    if personagem.esta_morto or monstro.esta_morto:
        return

def Movimento(personagem):
    while personagem.esta_vivo():
        print("Para qual caminho deseja seguir")
        Caminho = int (input (f"Escolha sabiamente {personagem.nome}  \n 1: para Frente \n\n 1: para Diereita \n\n 1: para Esquerda \n "))

        if cami

        print()