from monstros import Inimigo, Goblin, Lobo, Jacare, Golem
import random
from personagem import Personagem


personagem = Personagem
inimigo = Goblin(), Lobo(), Jacare(), Golem()
def esta_vivo(self):
        return self.vida > 0
def inimigo_aleatorio(personagem, inimigo):
    while personagem.nivel:
        if personagem.nivel <=5:
            return Goblin()
        elif personagem.nivel <=10:
            return random.choice([Goblin,Lobo,Jacare])()
        
        else:
            return random.choice([Golem,Lobo])()

def Movimento(personagem):
    while personagem:
        print("Para qual caminho deseja seguir")
        caminho = int (input (f"Escolha sabiamente   \n 1: para Frente \n 2: para Diereita \n 3: para Esquerda \n "))

        if caminho == 1:
            
        
           
                print('Você andou um pouco..')
                print(f'E logo  encontrou um {(inimigo_aleatorio)}!')
                Batalha(personagem, inimigo)
        if caminho == 2:
            print()

def Batalha(personagem, inimigo):
        print(f'\n você encontro {(inimigo_aleatorio)}')
        while personagem and inimigo:
        
            escolha_combate = int (input ('escolha 1-Atacar \n 2-atacar:'))
            if escolha_combate == 1 :
                print(f'Você encontrou um {(inimigo_aleatorio)}')
                personagem.atacar(inimigo)
                print(f'Você deu({personagem.atacar})')
                if inimigo(esta_vivo):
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
                    print (f'Você escapou do inimigo')
                    return 
        

