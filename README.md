# ⚽ Python Developer Handbook

Handbook de **Python**: exemplos curtos e exercícios práticos, do básico às funções, todos com o tema **futebol e Copa do Mundo** — seleções, jogadores, gols, figurinhas e partidas.

Cada arquivo é um programa independente e focado em um único conceito, numerado na ordem de estudo.

## 🚀 Como executar

Requer **Python 3.10+** (os exemplos usam `match/case`).

```bash
git clone https://github.com/JG-OLIVEIRA/python-developer-handbook.git
cd python-developer-handbook
python 01_basics/01_variables/01_variables.py
```

> Alguns programas são interativos e usam `input()` — responda no terminal.

## 🗺️ Conteúdo

### 1. Fundamentos — [`01_basics`](01_basics)

| Pasta | Assunto | Exemplos |
|---|---|---|
| [`01_variables`](01_basics/01_variables) | Variáveis | dados de uma seleção |
| [`02_types`](01_basics/02_types) | Tipos de dados | `type()`, `isinstance()`, conversão com `int()` |
| [`03_operators`](01_basics/03_operators) | Operadores | aritméticos, de comparação e lógicos |
| [`04_conditionals`](01_basics/04_conditionals) | Condicionais | `if/else`, `if/elif/else`, `match/case` |
| [`05_loops`](01_basics/05_loops) | Laços | `for` com `range()` |
| [`06_exceptions`](01_basics/06_exceptions) | Exceções | `try/except` validando entradas |

### 2. Estruturas de dados — [`02_data_structures`](02_data_structures)

| Pasta | Assunto | Exemplos |
|---|---|---|
| [`01_lists`](02_data_structures/01_lists) | Listas | álbum de figurinhas com menu |
| [`02_dictionaries`](02_data_structures/02_dictionaries) | Dicionários | placar de uma partida |
| [`03_sets`](02_data_structures/03_sets) | Conjuntos | seleções classificadas sem repetição |
| [`04_list_of_dicts`](02_data_structures/04_list_of_dicts) | Listas de dicionários | artilharia, estatísticas de partidas |

### 3. Funções — [`03_functions`](03_functions)

| Pasta | Assunto | Exemplos |
|---|---|---|
| [`01_defining_functions`](03_functions/01_defining_functions) | Definindo funções | `def` e chamada |
| [`02_parameters`](03_functions/02_parameters) | Parâmetros | type hints, ordem dos argumentos posicionais |
| [`03_return`](03_functions/03_return) | Retorno | `return`, média de notas, conversão de temperatura |
| [`04_keyword_arguments`](03_functions/04_keyword_arguments) | Argumentos nomeados | `nome="Alisson"`, misturando posicionais |
| [`05_default_parameters`](03_functions/05_default_parameters) | Valores padrão | estádio padrão, camisa padrão |
| [`06_args`](03_functions/06_args) | `*args` | listar jogadores, somar gols, convocação |
| [`07_kwargs`](03_functions/07_kwargs) | `**kwargs` | ficha de jogador, cadastro de time |
| [`08_args_and_kwargs`](03_functions/08_args_and_kwargs) | `*args` + `**kwargs` | súmula de partida |
| [`09_unpacking`](03_functions/09_unpacking) | Desempacotamento | `montar_confronto(*times)`, média com bônus, ficha com `**jogador`, gols de dois tempos |
| [`10_positional_only`](03_functions/10_positional_only) | Parâmetros só posicionais (`/`) | registro de placar |
| [`11_keyword_only`](03_functions/11_keyword_only) | Parâmetros só nomeados (`*`) | cadastro de jogador titular/reserva |
| [`12_full_signature`](03_functions/12_full_signature) | Assinatura completa | `/`, `*eventos`, nomeados e `**informacoes` no registro de um jogo |
| [`13_exercises`](03_functions/13_exercises) | Exercícios aplicados | pedido com desconto, consumo, meta de vendas, entrega, empréstimo |

## 🧩 Convenções

- **Pastas e arquivos** com prefixo numérico (`01_`, `02_`…) indicam a ordem sugerida de estudo.
- **Nomes de arquivos** em inglês; **código e mensagens** em português.
- Funções com **type hints** e **docstrings** no estilo Google a partir do módulo de funções.

## 📄 Licença

Distribuído sob a licença [MIT](LICENSE).
