from monstros import Inimigo, Goblin, Lobo, Jacare, Golem
import random
from personagem import Personagem


personagem = Personagem
inimigos = Goblin(), Lobo(), Jacare(), Golem()

def inimigo_aleatorio(personagem, inimigos):
    while personagem.nivel:
        if personagem.nivel <=5:
            return inimigos(Goblin())
        elif personagem.nivel <=10:
            return inimigos (random.choice([Goblin,Lobo,Jacare])())
        
        else:
            return random.choice([Golem,Lobo])()

def Movimento(personagem):
    while personagem:
        print("Para qual caminho deseja seguir")
        caminho = int (input (f"Escolha sabiamente   \n 1: para Frente \n 2: para Diereita \n 3: para Esquerda \n "))

        if caminho == 1:
            
        
           
                print("Você andou um pouco..")
                print(f"E logo  encontrou um {(inimigo_aleatorio)}!")
                Batalha(personagem, inimigos)
        if caminho == 2:
            print()
def atacar(self, inimigo):
        if not self.esta_vivo or not inimigo.esta_vivo:
            return

        # Garante que o ataque cause pelo menos 1 de dano.
        dano = max(1, self.ataque - inimigo.defesa)
        inimigo.vida = max(0, inimigo.vida - dano)

        print(
            f"{self.nome} causou {dano} de dano em {inimigo.nome} "
            f"(vida restante: {inimigo.vida})"
        )

        if not inimigo.esta_vivo:
            self.xp += inimigo.xp_dado
            print(f"{inimigo.nome} foi derrotado! +{inimigo.xp_dado} XP")
            self.meu_nivel()

            
def Batalha(personagem, inimigo):
        print(f"\n você encontro {(inimigo_aleatorio)}")
        while personagem and inimigo:
        
            escolha_combate = int (input ("escolha 1-Atacar \n 2-atacar:"))
            if escolha_combate == 1 :
                print(f"Você encontrou um {(inimigo_aleatorio)}")
                personagem.atacar(inimigo)
                print(f"Você deu({personagem.atacar})")
                if inimigos.esta_vivo:
                    inimigos.atacar(personagem)
                if personagem.esta_vivo:
                    personagem.atacar(inimigo)


            
            if escolha_combate == 2 :
                dado = random.randint(1,6)
                if dado <=3 :
                    if inimigo.esta_vivo:
                        inimigo.atacar(personagem)
                    if personagem.vida <=5 :
                        print("você morreu KKKKK")
                        return

                if dado >3 :
                    print (f"Você escapou do inimigo")
                    return 
        

