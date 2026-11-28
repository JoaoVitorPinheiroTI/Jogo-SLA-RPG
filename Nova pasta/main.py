from personagem import Personagem
from monstros import Goblin

heroi = Personagem('Atlas')
goblin = Goblin()

for _ in range(10):
    heroi.atacar(goblin)

print(heroi.xp)