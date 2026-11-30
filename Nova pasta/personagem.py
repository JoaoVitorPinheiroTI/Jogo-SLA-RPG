
class Personagem:
    @property
    def esta_vivo(self):
        return self.vida > 0   # define se meu personagem está vivo ou morto!
    
    def __init__(self, nome, vida=100, ataque=10, defesa=5):
        self.nome = nome
        self.vida = vida
        self.ataque= ataque
        self.defesa= defesa
        self.nivel= 1
        self.xp= 0

    def atacar(self, inimigo):
        if inimigo.vida <= 0:
            return
        dano = max(self.ataque - inimigo.defesa)
        inimigo.vida -= dano
        print(f'{self.nome} - vida: {self.vida}')
        if inimigo.vida <= 0:
            self.xp += inimigo.xp_dado
            print(f'{inimigo.nome} foi derrotado! +{inimigo.xp_dado} XP')
            self.meu_nivel()

    def meu_nivel(self):
        if self.xp >= 100:
            self.xp -= 100
            self.nivel += 1
            self.ataque += 10
            self.defesa += 5
            self.vida += 25
            print(f'{self.nome} subiu para o nível {self.nivel}!')
    