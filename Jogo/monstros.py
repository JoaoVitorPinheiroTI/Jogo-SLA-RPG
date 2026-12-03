import random


class Inimigo:
    @property
    def esta_vivo(self):
        return self.vida > 0  # define se meu monstro está vivo ou morto!

    def __init__(self, nome, vida, ataque, defesa, xp_dado):
        self.nome = nome
        self.vida = vida
        self.vida_maxima = vida
        self.ataque = ataque  # Status
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
        if not self.esta_vivo or not inimigo.esta_vivo:
            return
        dano = max(1, self.ataque - inimigo.defesa)
        if inimigo.defendendo:
            dano = max(1, dano // 2)
            inimigo.defendendo = False
            print(f"{inimigo.nome} defendeu parte do ataque!")
        inimigo.vida = max(0, inimigo.vida - dano)
        print(
    f"{self.nome} causou {dano} de dano em {inimigo.nome}! "
    f"Vida restante: ({inimigo.vida}/{inimigo.vida_maxima})"
)


class Goblin(Inimigo):
    def __init__(self):
        super().__init__(nome="goblin", vida=40, ataque=8, defesa=3, xp_dado=30)
        self.chance_esquiva = 0.15      #tem 15% de chance de se esquivar! hehe


class Lobo(Inimigo):
    def atacar(self, inimigo):
        if not self.esta_vivo or not inimigo.esta_vivo:
            return
        super().atacar(inimigo)

        if inimigo.esta_vivo and random.random() < 0.3:
            print("O lobo usa mordida sangrenta! Ataque duplo!")
            super().atacar(inimigo)

    def __init__(self):
        super().__init__(
            nome="lobo de sangue", vida=120, ataque=24, defesa=10, xp_dado=80
        )


class Jacare(Inimigo):
    def atacar(self, inimigo):
        if not self.esta_vivo or not inimigo.esta_vivo:
            return
        super().atacar(inimigo)
        if inimigo.esta_vivo and random.random() < 0.2:  # 20% de chance de ocorrer!
            print("O Jacaré usou o ataque de mandibula rotatoria!")
            super().atacar(inimigo)

    def __init__(self):
        super().__init__(nome="Jacaré", vida=220, ataque=36, defesa=22, xp_dado=180)


class Golem(Inimigo):
    def atacar(self, inimigo):
        if not self.esta_vivo or not inimigo.esta_vivo:
            return
        if random.random() < 0.01:  # 1% de chance de ocorrer!
            dano = max((1, self.ataque * 4) - inimigo.defesa)
            inimigo.vida = max(1, inimigo.vida - dano, 0)
            print(f"{self.nome} usa Golpe Mortal!")
            print(f"Vida restante de {inimigo.nome}: {inimigo.vida}")
        else:
            super().atacar(inimigo)

    def __init__(self):
        super().__init__(
            nome="Golem demonico", vida=450, ataque=45, defesa=30, xp_dado=500
        )

