from monstros import Inimigo
import random
from personagem import Personagem






def Movimento(personagem):
    while Personagem.esta_vivo:
        print("Para qual caminho deseja seguir")
        caminho = int (input (f"Escolha sabiamente   \n 1: para Frente \n 2: para Diereita \n 2: para Esquerda \n "))

        if caminho == 1:
            sorteio=random.uniform(0,100)
            if sorteio <=10:
                print('Você andou um pouco..')
                print(f'E logo  encontrou um {Inimigo.nome}!')
                Personagem(Batalha)
        if caminho == 2:
            print()

def Batalha(personagem, monstro):
    print(f'\n você encontro {monstro.nome}')
    while Personagem.esta_vivo and monstro.esta_vivo:
       
        escolha_combate = int (input ('escolha 1-Atacar \n 2-atacar:'))
        if escolha_combate == 1 :
            print(f'Você encontrou um {monstro.nome}')
            personagem.atacar(monstro)
            if monstro.esta_vivo:
                monstro.atacar(personagem)
            if personagem.esta_vivo:
                personagem.atacar(monstro)


         
        if escolha_combate == 2 :
             dado = random.randint(1,6)
             if dado <=3 :
                if monstro.esta_vivo:
                    monstro.atacar(personagem)
                if personagem.vida <=5 :
                    print('você morreu KKKKK')
                    return

             if dado >3 :
                print (f'Você escapou do Inimigo')
                return 
    

