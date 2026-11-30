# Jogo SLA RPG

Um RPG de terminal em Python, criado por dois amigos como projeto de aprendizado e diversão. O jogo está em desenvolvimento e suas mecânicas ainda podem mudar.

## O que já existe

- Personagem com vida, ataque, defesa, experiência e níveis.
- Inimigos com atributos próprios: goblin, lobo de sangue, jacaré e golem demoníaco.
- Ataques especiais para alguns inimigos.
- Sistema inicial de batalha, fuga e movimentação, ainda em construção.

## Como executar

É necessário ter o Python 3 instalado. No terminal, na pasta raiz do projeto, execute:

```powershell
python "Nova pasta/main.py"
```

> **Estado atual:** o jogo ainda não inicia corretamente. O arquivo `movimento.py` contém código incompleto, e o fluxo de combate precisa de ajustes. O comando acima será o ponto de entrada após essas correções.

## Estrutura do projeto

```text
Nova pasta/
├── main.py        # Ponto de entrada do jogo
├── personagem.py  # Personagem, ataques e progressão
├── monstros.py    # Inimigos e ataques especiais
└── movimento.py   # Batalha e movimentação em desenvolvimento
```

## Próximos passos

- Corrigir a inicialização e completar o fluxo de batalha.
- Permitir atacar ou fugir e validar as escolhas do jogador.
- Completar a movimentação e os encontros com inimigos.
- Ajustar o equilíbrio dos combates e a progressão de níveis.
- Adicionar testes para as principais regras do jogo.
