from monstros import  Goblin, Lobo, Jacare, Golem
import random





def menu(personagem):
        while personagem.esta_vivo():
            input("4: Retornar ao Menu")

def inimigos_aleatorio(personagem):

        if personagem.nivel <=5:
            return Goblin()
        elif personagem.nivel <=10:
            return random.choice([Goblin,Lobo,Jacare])()
        
        else:
            return random.choice([Golem,Lobo])()


def Movimento(personagem):
    while personagem.esta_vivo:
        
        print("Para qual caminho deseja seguir")
        caminho = int (input (f"Escolha sabiamente   \n 1: para Frente \n 2: para Diereita \n 3: para Esquerda \n 4: menu \n "))

        if caminho == 1:
            inimigo = inimigos_aleatorio(personagem)
            print("Você andou um pouco..")
            print(f"E logo  encontrou um {inimigo.nome }!")
            Batalha(personagem, inimigo)
        if caminho == 2:
            print("Você andou um pouco..")
            continue
        if caminho == 3:
            print("Você andou um pouco..")
            continue
        if caminho == 4:
            return menu
        
def atacar(self, inimigos):
        if not self.esta_vivo or not inimigos.esta_vivo:
            return

        # Garante que o ataque cause pelo menos 1 de dano.
        dano = max(1, self.ataque - inimigos.defesa)
        inimigos.vida = max(0, inimigos.vida - dano)

        print(
            f"{self.nome} causou {dano} de dano em {inimigos.nome} "
            f"(vida restante: {inimigos.vida})"
        )

        if not inimigos.esta_vivo:
            self.xp += inimigos.xp_dado
            print(f"{inimigos.nome} foi derrotado! +{inimigos.xp_dado} XP")
            self.meu_nivel()

            
def Batalha(personagem, inimigos):
        print(f"\n você encontro {(inimigos_aleatorio)}")
        while personagem.esta_vivo and inimigos.esta_vivo:
        
            escolha_combate = int (input ("escolha 1-Atacar \n 2-Fugir:\n"))
            if escolha_combate == 1 :
                print(f"Você encontrou um {(inimigos_aleatorio)}")
                personagem.atacar(inimigos)
                print(f"Você deu({personagem.atacar})")
                if inimigos.esta_vivo:
                    inimigos.atacar(personagem)
                if personagem.esta_vivo:
                    personagem.atacar(inimigos)


            
            if escolha_combate == 2 :
                dado = random.randint(1,6)
                if dado <=3 :
                    if inimigos.esta_vivo:
                        inimigos.atacar(personagem)
                    if personagem.vida <=5 :
                        print("você morreu KKKKK")
                        return

                if dado >3 :
                    print (f"Você escapou do inimigos")
                    return 
        

