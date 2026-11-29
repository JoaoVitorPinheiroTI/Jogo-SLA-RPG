
class Inimigo:
    def __init__(self, nome, vida, ataque, defesa, xp_dado):                       
        self.nome = nome
        self.vida = vida 
        self.ataque = ataque                              #Status
        self.defesa = defesa
        self.xp_dado = xp_dado

    def atacar(self, inimigo):
        dano = max(0, self.ataque - self.defesa)          #Nunca pode ser negativo, prestar atenção.
        inimigo.vida -= dano
        print(f'{self.nome} atacou! {inimigo.nome} e causou {dano} de dano!')


class Goblin(Inimigo):
    def __init__(self):
        super().__init__(self, nome='goblin', vida=40, ataque=8, defesa= 3, xp_dado=30)

class Lobo(Inimigo) :
    def __init__(self):
        super().__init__(self, nome='lobo de sangue', vida=120, ataque=24, defesa= 10, xp_dado=80)

class Jacare(Inimigo) :
    def __init__(self):
        super().__init__(self, nome='Jacaré', vida=220, ataque=36, defesa= 22, xp_dado=180)

class Golem(Inimigo) :
    def __init__(self):
        super().__init__(self, nome='Golem demonico', vida=450, ataque=45, defesa= 30, xp_dado=500)

        


