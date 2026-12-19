# python-lab — instruções para o Claude

Repositório de estudos de Python com exemplos curtos e exercícios, todos com tema de futebol/Copa do Mundo. Cada arquivo `.py` é um programa independente sobre um único conceito.

## Sempre que um arquivo for criado, movido ou renomeado

Ao final de qualquer tarefa que mexa em programas, **verifique a organização do repositório inteiro** (inclusive arquivos novos que o usuário criou sem nome, como `25.py`) e corrija o que estiver fora do padrão abaixo. Depois, **atualize o README.md**.

### Estrutura de pastas

```
<NN>_<modulo>/            # módulo de estudo: 01_basics, 02_data_structures, 03_functions...
  <NN>_<assunto>/         # um conceito por pasta: 06_args, 07_kwargs...
    <NN>_<descricao>.py   # um programa por arquivo
```

- **Três níveis**: módulo → assunto → arquivo. Nenhum `.py` solto direto na pasta do módulo nem na raiz.
- **Prefixo numérico com dois dígitos** (`01_`, `02_`…) em módulos, assuntos e arquivos, indicando a ordem de estudo. Recomece em `01_` dentro de cada pasta.
- **Nomes em inglês, `snake_case`**, descrevendo o que o programa faz (`02_sum_goals.py`, não `19.py`).
- **Classifique pelo conceito principal** que o programa ensina: leia o código antes de decidir a pasta. Se um programa usa `*args` e `**kwargs` juntos, ele vai para `08_args_and_kwargs`, não para `06_args`.
- **Exercícios aplicados** que combinam vários conceitos de um módulo vão para a pasta `<NN>_exercises` desse módulo, que fica sempre como a última pasta.
- **Assunto novo** → crie uma pasta nova com o próximo número; se ele se encaixa melhor antes de um assunto existente, renumere as pastas seguintes.
- **Módulo novo** (ex.: `04_files`, `05_oop`) → crie com o próximo número de módulo.
- Mova e renomeie com `git mv` quando o arquivo já estiver versionado, para preservar o histórico. Arquivos fora do git usam `mv` normal.
- **Não altere o conteúdo do código** ao reorganizar; apenas mova e renomeie.
- Não deixe pastas vazias para trás.

### README.md

O README é o mapa de estudos do repositório e deve refletir **exatamente** a estrutura atual:

- Uma seção por módulo (`### N. Nome — [pasta](pasta)`), na ordem numérica.
- Em cada seção, uma tabela `| Pasta | Assunto | Exemplos |` com uma linha por pasta de assunto, link relativo para a pasta, o conceito em português e um resumo curto dos exemplos (tema futebol).
- Ao criar, renomear, mover ou remover pastas/arquivos, atualize as tabelas, links e números correspondentes.
- Se um recurso novo exigir uma versão mais recente do Python, atualize a seção "Como executar".
- Mantenha o tom, os emojis e as seções existentes; escreva em português.

## Convenções de código

- Código, variáveis, mensagens e docstrings em **português**; nomes de arquivos e pastas em **inglês**.
- Funções com **type hints** e **docstrings no estilo Google** (`Args:` / `Returns:`).
- Exemplos com tema de futebol (seleções, jogadores, gols, partidas, figurinhas).
- Requer Python 3.10+.

## Git

- Mensagens de commit em inglês, no imperativo (ex.: `Add *args examples`).
- Só faça commit ou push quando o usuário pedir.
