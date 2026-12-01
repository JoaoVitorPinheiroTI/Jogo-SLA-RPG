from personagem import Personagem
from monstros import Inimigo
from movimento import Movimento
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


while True:
    print('Bem vindo ao nosso Rpg de texto bora textar macaco!!!')

    comeco = int(input('Escolha as Opçoes:\n 1- Iniciar o Jogo\n  2- Sair\n'))
    if comeco == 1: 
        print('Você acorda em um mundo estranho sem se lembra seu nome, olha em volta, e logo encontra um viajante')
        print('Viajante: Ola jovem, dificil encontra alguem por aqui, qual seu nome?')
        heroi.nome = input('escolha um nome para seu personagem: ')
        print(f'bem vindo {heroi.nome}')
        Movimento(heroi)

    
    elif comeco == 2:
        break

    
        


