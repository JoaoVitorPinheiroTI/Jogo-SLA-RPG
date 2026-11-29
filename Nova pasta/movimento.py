from monstros import Inimigo
import random
from personagem import Personagem
dado = random.randint(1,6)
def Batalha(personagem, monstro):
    print(f'\n você encontro {monstro.Inimigo}')
    while personagem.esta_vivo() and monstro.esta_vivo():
        escolha_combate = int (input ('escolha 1-Atacar \n 2-atacar:'))
        if escolha_combate == 1 :
            print(f'Você encontrou um {monstro.nome}')
            personagem.atacar(monstro)
            if monstro.esta_vivo():
               monstro.atacar(personagem)
            return escolha_combate
               

         
        elif escolha_combate == 2 :
             if dado <=3 :
                if monstro.esta_vivo():
                    monstro.atacar(personagem)
                elif personagem.vida <=5 :
                    return

             if dado >3 :
                print (f'Você escapou do Inimigo')
            
                
        