# Jogo SLA RPG

Um RPG de terminal em Python, criado por dois amigos como projeto de aprendizado e diversão. O jogo está em desenvolvimento e suas mecânicas ainda podem mudar.

## O que já existe

- Personagem com vida, ataque, defesa, experiência e níveis.
- Goblin, lobo de sangue, jacaré e golem demoníaco, cada um com atributos próprios.
- Ataques especiais para alguns inimigos.
- Versões iniciais de movimentação, encontros, combate e fuga.

## Como executar

É necessário ter o Python 3 instalado. No terminal, na pasta raiz do projeto, execute:

```powershell
python "Jogo/main.py"
```

O jogo está em desenvolvimento: o fluxo de menus e combate ainda precisa de correções, então algumas ações podem não funcionar como esperado.

## Estrutura do projeto

```text
Jogo/
├── main.py        # Ponto de entrada e menu inicial
├── personagem.py  # Personagem, ataques e progressão
├── monstros.py    # Inimigos e ataques especiais
└── movimento.py   # Movimentação, encontros e combate
```

## Próximos passos

### Corrigir a base

- Manter o mesmo personagem entre as opções do menu e corrigir o retorno ao menu.
- Organizar os turnos para que cada participante ataque uma vez por rodada.
- Corrigir o ataque duplo do lobo e o cálculo do golpe especial do golem.
- Validar as entradas do jogador e completar a movimentação e a fuga.
- Adicionar testes para as principais regras do jogo.

### Melhorar personagem e monstros

- Testar e ajustar os atributos dos inimigos e os ganhos por nível.
- Adicionar uma ação de defesa e poções de cura limitadas.
- Permitir que o jogador escolha melhorias ao subir de nível.
- Dar habilidades distintas aos monstros, como esquiva para o goblin e uma mordida que dificulte a fuga para o jacaré.
- Fazer o golem avisar antes de usar um golpe poderoso, permitindo que o jogador reaja.
