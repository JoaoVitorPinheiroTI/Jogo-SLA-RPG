from monstros import Goblin
import random
from personagem import Personagem
def Batalha(personagem, monstro):
    print(f'\n você encontro {monstro.nome}')
    while personagem.esta_vivo and monstro.esta_vivo:
        escolha_combate = input ('escolha 1-Atacar \n 2-atacar:')
        if escolha_combate == 1 :
            print(f'Você encontrou um {monstro}')
            personagem.atacar(monstro)
            if monstro.esta_vivo():
               monstro.atacar(personagem)
               

         
        elif escolha_combate == 2 :
            if random.randint(1,6):
             if random <=3 :
                return 1
             if random >3 :
                print (f'Você escapou do Inimigo')
            
                
        