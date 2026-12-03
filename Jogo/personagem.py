import random


class Personagem:
    def __init__(self, nome, vida=100, ataque=10, defesa=5):
        self.nome = nome
        self.vida_maxima = vida
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.nivel = 1
        self.xp = 0
        self.defendendo = False
        self.pocoes = 3

    @property
    def esta_vivo(self):
        return self.vida > 0

    def mostrar_status(self):
        
        print(f"\n--- Status de {self.nome} ---")
        print(f"Vida: {self.vida}/{self.vida_maxima}")
        print(f"Nível: {self.nivel}")
        print(f"XP: {self.xp}/100")
        print(f"Ataque: {self.ataque}")
        print(f"Defesa: {self.defesa}")

    def atacar(self, inimigo):
        if not self.esta_vivo or not inimigo.esta_vivo:
            return

        chance_esquiva = getattr(inimigo, 'chance_esquiva', 0)

        if random.random() < chance_esquiva:
            print(f'{inimigo.nome} esquivou do ataque!')
            return

        # Garante que o ataque cause pelo menos 1 de dano.
        dano = max(1, self.ataque - inimigo.defesa)
        inimigo.vida = max(0, inimigo.vida - dano)

        print(
            f"{self.nome} causou {dano} de dano em {inimigo.nome} "
            f"(vida Goblin: {inimigo.vida}/{inimigo.vida_maxima})"
        )

        if not inimigo.esta_vivo:
            self.xp += inimigo.xp_dado
            print(f"{inimigo.nome} foi derrotado! +{inimigo.xp_dado} XP")
            print(f'Você possui {self.xp} XP\n Nivel {self.nivel}')
            self.meu_nivel()

    def defender(self):
        self.defendendo = True
        print(f"{self.nome} se preparou para defender o próximo golpe!")

    def usar_pocao(self):
        if self.pocoes <= 0:
            print("Você não tem mais poções!")
            return False

        if self.vida == self.vida_maxima:
            print("Sua vida já está cheia!")
            return False

        self.pocoes -= 1
        self.vida = min(self.vida + 30, self.vida_maxima)
        print(f"{self.nome} usou uma poção! Vida: {self.vida}/{self.vida_maxima}")
        print(f"Poções restantes: {self.pocoes}")
        return True

   

    def meu_nivel(self):
        while self.xp >= 100:
            self.xp -= 100
            self.nivel += 1
            self.ataque += 10
            self.defesa += 5

            # Aumenta a vida máxima e recupera 25 pontos de vida.
            self.vida_maxima += 25
            self.vida = min(self.vida + 25, self.vida_maxima)

            print(f"{self.nome} subiu para o nível {self.nivel}!")