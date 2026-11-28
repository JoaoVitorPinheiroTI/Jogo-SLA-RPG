class Personagem:
    def __init__(self, nome, vida=100, ataque=10, defesa=5):
        self.nome = nome
        self.vida = vida
        self.ataque= ataque
        self.defesa= defesa
        self.nivel= 1
        self.xp= 0

    def atacar(self, inimigo):
        inimigo.vida -= self.ataque
        print(f'{self.nome} - vida: {self.vida}')
        if inimigo.vida <= 0:
            self.xp += inimigo.xp_dado
            print(f'{inimigo.nome}')
    
    