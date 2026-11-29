from personagem import Personagem
from monstros import Goblin

banner = r"""
 ____   _         _       ____   ____    ____
/ ___| | |       / \     |  _ \ |  _ \  / ___|
\___ \ | |      / _ \    | |_) || |_) || |  _
 ___) || |___  / ___ \   |  _ < |  __/ | |_| |
|____/ |_____|/_/   \_\  |_| \_\|_|     \____|

"""

print(banner)
print('Versão v0.1 \n')


heroi = Personagem('Atlas')
goblin = Goblin()

for _ in range(10):
    heroi.atacar(goblin)

print(heroi.xp)