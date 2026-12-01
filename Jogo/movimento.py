from monstros import Inimigo,Goblin, Lobo, Jacare, Golem
import random
from personagem import Personagem


personagem = Personagem


def inimigo_aleatorio(inimigo):
    while personagem.self.nivel:
        if personagem.self.nivel <5:
            return Goblin(Inimigo) 

def Movimento(personagem,inimigo):
    while personagem.esta_vivo:
        print("Para qual caminho deseja seguir")
        caminho = int (input (f"Escolha sabiamente   \n 1: para Frente \n 2: para Diereita \n 2: para Esquerda \n "))

        if caminho == 1:
            
        
           
                print('Você andou um pouco..')
                print(f'E logo  encontrou um {inimigo}!')
                Batalha(personagem, inimigo)
        if caminho == 2:
            print()

def Batalha(personagem, inimigo):
    print(f'\n você encontro {inimigo.nome}')
    while personagem.esta_vivo and inimigo.esta_vivo:
       
        escolha_combate = int (input ('escolha 1-Atacar \n 2-atacar:'))
        if escolha_combate == 1 :
            print(f'Você encontrou um {inimigo.nome}')
            personagem.atacar(inimigo)
            if inimigo.esta_vivo:
                inimigo.atacar(personagem)
            if personagem.esta_vivo:
                continue


         
        if escolha_combate == 2 :
             dado = random.randint(1,6)
             if dado <=3 :
                if inimigo.esta_vivo:
                    inimigo.atacar(personagem)
                if personagem.vida <=5 :
                    print('você morreu KKKKK')
                    return

             if dado >3 :
                print (f'Você escapou do Inimigo')
                return 
    

