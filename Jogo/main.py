from personagem import Personagem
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


criar = input('crie seu personagem 1guerreiro  2 mago 3arqueiro')
cria= Personagem('nome')

while Personagem.esta_vivo:
    
    personagem = Personagem('nome','mostrar_status')
    print('Bem vindo ao nosso Rpg de texto bora testar macaco!!!')

    comeco = int(input('Escolha as Opçoes:\n 1- Iniciar o Jogo\n 2- status \n 3-Sair\n'))
    if comeco == 1: 
        print('Você acorda em um mundo estranho sem se lembra seu nome, olha em volta, e logo encontra um viajante')
        print('Viajante: Ola jovem, dificil encontra alguem por aqui, qual seu nome?')
        personagem.nome = input('escolha um nome para seu personagem: ')
        print(f'bem vindo {personagem.nome}')
        Movimento(personagem)
        
    elif comeco == 2 :

        personagem.mostrar_status()
        
    
    elif comeco == 3:
        break




