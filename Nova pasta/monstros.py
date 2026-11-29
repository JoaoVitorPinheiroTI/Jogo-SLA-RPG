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
    def __init__(self, nome='lobo', vida=100, ataque=25, defesa=18, xp_dado= 100):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
            inimigo.vida -= self.ataque
            print(f'{self.nome} atacou! {inimigo.nome} - vida: {inimigo.vida}')


        

