
class Inimigo:
<<<<<<< HEAD
=======
    @property
    def vivo(self):
        return self.vida > 0    # define se meu monstro está vivo ou morto!
>>>>>>> parent of 1d5c0fc (Corrigir atributos de combate e habilidades dos inimigos)
    def __init__(self, nome, vida, ataque, defesa, xp_dado):                       
        self.nome = nome
        self.vida = vida 
        self.ataque = ataque                              #Status
        self.defesa = defesa
        self.xp_dado = xp_dado
    @property
    def esta_vivo(self):
        return self.vida > 0

    def atacar(self, inimigo):
        dano = max(1, self.ataque *100/ (100 + inimigo.defesa))         
        inimigo.vida = max(0, inimigo.vida - dano)
        print(f'{self.nome} atacou! {inimigo.nome} e causou {dano} de dano!')

import random

class Goblin(Inimigo):
    def __init__(self):
        super().__init__(nome='goblin', vida=40, ataque=8, defesa= 3, xp_dado=30)

class Lobo(Inimigo) :
    def atacar(self, inimigo):
        super().atacar(Inimigo)
        if random.random() < 0.3:   # 30% de chance de ocorrer!
            print('O lobo usa mordida sangrenta! ataque duplo!')
            super().atacar(inimigo)
    
    def __init__(self):
        super().__init__(nome='lobo de sangue', vida=120, ataque=24, defesa= 10, xp_dado=80)

class Jacare(Inimigo) :
    def atacar(self, inimigo):
        super().atacar(inimigo)
        if random.random() < 0.2:    # 20% de chance de ocorrer!
            print('O Jacaré usou o ataque de mandibula rotatoria!')
            super().atacar(inimigo)
    
    def __init__(self):
        super().__init__(nome='Jacaré', vida=220, ataque=36, defesa= 22, xp_dado=180)

class Golem(Inimigo) :
    def atacar(self, inimigo):
            super().atacar(inimigo)
            if random.random() < 0.01:
                dano = (self.ataque * 4) - inimigo.defesa
                print(f'{self.nome} usa Golpe Mortal!')
            else:
                dano = self.ataque - self.defesa
<<<<<<< HEAD
=======

        
>>>>>>> parent of 1d5c0fc (Corrigir atributos de combate e habilidades dos inimigos)

        
    def __init__(self):
        super().__init__(nome='Golem demonico', vida=450, ataque=45, defesa= 30, xp_dado=500)

        


