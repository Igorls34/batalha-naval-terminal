# Batalha Naval - Terminal (Arquitetura MVP)

Este é um jogo de Batalha Naval clássico desenvolvido em Python, refatorado para seguir o padrão **MVP (Model-View-Presenter)**. Esta estrutura separa claramente a lógica de negócio, a interface do usuário e a orquestração do fluxo do jogo, seguindo princípios de **Clean Code** e **SOLID**.

## 🏗️ Arquitetura do Projeto

O projeto está organizado da seguinte forma:

- **`src/models/`**: Contém a lógica de negócio e as regras do jogo (Navio, Tabuleiro, Jogador). É totalmente independente da interface.
- **`src/views/`**: Responsável apenas pela entrada e saída de dados (Terminal). Não conhece as regras do jogo.
- **`src/presenters/`**: Atua como o intermediário. Recebe as ações do usuário via View, aplica a lógica nos Models e atualiza a View com o novo estado.
- **`main.py`**: O ponto de entrada que instancia os componentes e inicia a aplicação.

## 🚀 Como Executar

1. Certifique-se de ter o Python 3.x instalado.
2. No diretório raiz do projeto, execute:
   ```bash
   python main.py
   ```

## 🎮 Funcionalidades

- **Jogador vs CPU**: IA que não repete tiros.
- **Posicionamento Híbrido**: Escolha entre posicionamento manual ou aleatório.
- **Validação de Entrada**: Tratamento completo para coordenadas inválidas e direções.
- **Interface Limpa**: Exibição side-by-side dos tabuleiros para melhor UX no terminal.

## 🛠️ Detalhes Técnicos

- **POO Avançada**: Uso de herança, encapsulamento e composição.
- **Type Hinting**: Código tipado para melhor legibilidade e suporte de IDEs.
- **Manutenibilidade**: A separação de responsabilidades permite alterar a interface (ex: migrar para uma GUI) sem tocar na lógica do jogo.

---
Desenvolvido para portfólios que buscam demonstrar conhecimento em arquitetura de software e Python idiomático.
