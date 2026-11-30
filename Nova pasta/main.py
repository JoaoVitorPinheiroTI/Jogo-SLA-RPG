from personagem import Personagem
from monstros import Goblin
from movimento import Batalha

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

while Personagem.vida >=1 or Goblin.vida >=1:
    heroi.atacar(goblin)

    print(heroi.xp)  
    Print('dssds')

