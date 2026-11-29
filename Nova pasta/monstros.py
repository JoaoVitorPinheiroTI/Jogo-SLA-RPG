
class Goblin:
    def __init__(self, nome='goblin', vida=100, ataque= 5, defesa=6, xp_dado= 50):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
        inimigo.vida -= self.ataque
        print(f'{self.nome} atacou! {inimigo.nome} - vida: {inimigo.vida}')



class Lobo:
    def __init__(self, nome='lobo', vida=250, ataque=25, defesa=18, xp_dado= 100):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
            inimigo.vida -= self.ataque
            print(f'{self.nome} atacou! {inimigo.nome} - vida: {inimigo.vida}')

class Jacare :
    def __init__(self, nome='Jacaré', vida=400, ataque=47, defesa=30, xp_dado= 230):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
            inimigo.vida -= self.ataque
            print(f'{self.nome} atacou! {inimigo.nome} - vida: {inimigo.vida}')

class Boss :
    def __init__(self, nome='Azazel', vida=1250, ataque=390, defesa=450, xp_dado= 1000):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
            inimigo.vida -= self.ataque
            print(f'{self.nome} atacou! {inimigo.nome} - vida: {inimigo.vida}')


        


