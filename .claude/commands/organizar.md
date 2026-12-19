---
description: Organiza pastas e arquivos do python-lab e atualiza o README
argument-hint: "[pasta ou arquivo específico (opcional)]"
---

Organize o repositório seguindo **exatamente** as regras da seção "Sempre que um arquivo for criado, movido ou renomeado" do `CLAUDE.md`.

Escopo: $ARGUMENTS
(Se vazio, revise o repositório inteiro.)

## Passos

1. **Mapear**: liste todos os arquivos versionados e não versionados (`git ls-files --cached --others --exclude-standard`), ignorando `.git`, `.claude`, `README.md`, `CLAUDE.md` e `LICENSE`.
2. **Encontrar o que está fora do padrão**: `.py` solto na raiz ou na pasta do módulo, nome sem prefixo numérico de dois dígitos, nome genérico (como `25.py`), nome fora de `snake_case` em inglês, arquivo na pasta errada, numeração com buracos ou fora de ordem, pastas vazias.
3. **Ler o código** de cada arquivo novo ou suspeito para decidir o conceito principal e a pasta certa.
4. **Mostrar o plano**: uma tabela `origem → destino` antes de mover qualquer coisa. Se nada precisar mudar, diga isso e pule para o passo 6.
5. **Aplicar**: use `git mv` para arquivos versionados e `mv` para os não versionados. Não altere o conteúdo dos programas e não deixe pastas vazias.
6. **Atualizar o README.md** para refletir exatamente a estrutura final: seções por módulo, tabelas `| Pasta | Assunto | Exemplos |`, links e números corretos.
7. **Verificar**: liste a árvore final e confira que todo link do README aponta para uma pasta que existe.
8. **Resumir** em português o que foi movido e renomeado, e o que mudou no README.

Não faça commit nem push; só se o usuário pedir.
