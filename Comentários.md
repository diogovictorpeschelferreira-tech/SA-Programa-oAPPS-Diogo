# Devolutiva formativa — B4 da SA

**Estudante:** Diogo Victor  
**Turma:** Rio Negrinho — Tarde  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** EduPortal — Gestão de notas  
**Atividade:** Banco de dados e operações CRUD  
**Referência da revisão:** 02/12/2026  
**Arquivo analisado:** `codigo/app.py`

## O que você já conseguiu desenvolver

Diogo, o EduPortal deixou de depender exclusivamente dos dados utilizados durante a execução da aplicação.

A versão atual integra SQLite às funcionalidades de cadastro, consulta, atualização e exclusão de estudantes.

Essa alteração é importante porque os registros acadêmicos precisam permanecer disponíveis para consultas posteriores.

Pontos positivos identificados:

- Utilização do SQLite para armazenamento dos alunos.
- Organização do caminho do banco de dados com `Path`.
- Implementação de comandos INSERT, SELECT, UPDATE e DELETE.
- Utilização de consultas parametrizadas.
- Criação de rotas específicas para edição e exclusão.
- Integração das operações com a aplicação Flask.
- Utilização de gerenciadores de contexto para as conexões.

## Comparação com a devolutiva anterior

### 1. Integração entre interface e Python — MANTIDA

O projeto continua utilizando Flask para processar as operações realizadas pelo usuário.

### 2. Persistência das informações — ATENDIDO

Os dados dos alunos passaram a ser armazenados no SQLite.

### 3. Gerenciamento dos registros — ATENDIDO NO CÓDIGO

Existem operações para cadastrar, consultar, atualizar e excluir estudantes.

## O que precisa ser corrigido

### 4. Manter as validações durante a edição

Não basta verificar as informações apenas durante o cadastro.

A atualização de um aluno também precisa rejeitar idades inválidas e notas fora dos limites estabelecidos.

**Como melhorar:** criar uma função de validação reutilizada tanto pelo cadastro quanto pela edição.

### 5. Verificar identificadores inexistentes

As rotas de edição e exclusão recebem o ID do estudante.

Caso esse identificador não exista, o sistema não deve apresentar uma confirmação incorreta.

**Como melhorar:** verificar o resultado das consultas e informar quando o aluno não for encontrado.

### 6. Garantir a atualização correta da média

Quando uma nota é modificada, a média e a situação acadêmica precisam refletir os novos valores.

Confira se a classificação é calculada utilizando as informações atualizadas do banco.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Cadastrar aluno com notas 8, 7 e 9 | Média igual a 8 |
| Alterar a primeira nota para 5 | A média é recalculada |
| Informar nota superior a 10 | A operação é rejeitada |
| Editar um ID inexistente | O sistema informa que o aluno não existe |
| Excluir um aluno e reiniciar | O registro permanece excluído |

## Prioridades para a próxima versão

- [ ] Conferir as validações de cadastro e edição.
- [ ] Testar os limites das classificações.
- [ ] Tratar identificadores inexistentes.
- [ ] Documentar a estrutura do banco.
- [ ] Demonstrar a persistência após reiniciar.

## Mensagem final

Diogo, o projeto apresenta uma aplicação adequada das operações CRUD ao gerenciamento escolar.

Na apresentação, demonstre que editar a nota de um estudante modifica efetivamente o registro armazenado e também os resultados apresentados na interface.

Esse será um bom exemplo da relação entre banco de dados e regras de negócio.
