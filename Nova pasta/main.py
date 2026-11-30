from personagem import Personagem
from monstros import Goblin
from movimento import Movimento

banner = r"""
 ____   _         _       ____   ____    ____
/ ___| | |       / \     |  _ \ |  _ \  / ___|
\___ \ | |      / _ \    | |_) || |_) || |  _
 ___) || |___  / ___ \   |  _ < |  __/ | |_| |
|____/ |_____|/_/   \_\  |_| \_\|_|     \____|
"""

print(banner)
print('Versão v0.1 \n')

movimento = Movimento
heroi = Personagem('Atlas')
goblin = Goblin()
while True:
    print('Bem vindo ao nosso Rpg de texto bora textar macaco!!!')

    comeco = int(input('Escolha as Opçoes:\n 1- Iniciar o Jogo\n  2- Sair\n'))
    if comeco == 1: 
        Personagem(Movimento)
        


