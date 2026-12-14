# Sistema de Controle de Estoque — PIT-II

Aplicação web feita com **Python (Flask) + MySQL**, no padrão **MVC**, para o
Projeto Integrador Transdisciplinar em Sistemas de Informação II.

## Funcionalidades
- Cadastro, edição e exclusão de **categorias** e **produtos**
- **Movimentações** de entrada e saída, com bloqueio de saída acima do saldo
- **Painel** com totais e alerta de produtos abaixo do estoque mínimo
- Busca de produtos por nome ou código
- Validação de formulários (servidor e navegador) e mensagens de feedback

## Estrutura (MVC)
```
app.py               # inicialização do Flask
config.py            # configurações (variáveis de ambiente)
models/              # Model: acesso ao MySQL (categoria, produto, movimentacao)
controllers/         # Controller: rotas e validação
templates/           # View: HTML (Jinja2)
static/              # CSS e JavaScript
database/schema.sql  # projeto físico do banco + dados de exemplo
tests/               # testes automatizados (pytest)
```

## Como executar
1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Crie o banco (MySQL 8+):
   ```
   mysql -u root -p < database/schema.sql
   ```
3. Configure o acesso (opcional; valores padrão entre parênteses):
   ```
   export DB_HOST=localhost   # (localhost)
   export DB_USER=root        # (root)
   export DB_PASSWORD=suasenha
   export DB_NAME=estoque_pit2
   ```
   No Windows (PowerShell): `$env:DB_PASSWORD="suasenha"`
4. Inicie:
   ```
   python app.py
   ```
   Acesse http://127.0.0.1:5000

## Testes
```
python -m pytest -v
```
Os testes de rotas usam dublês dos models e **não precisam de MySQL**.

## Modelo de dados
`categorias (1) — (N) produtos (1) — (N) movimentacoes`

| Tabela | Principais campos |
|---|---|
| categorias | id, nome (único), descricao |
| produtos | id, codigo (único), nome, categoria_id (FK), preco, quantidade, estoque_minimo |
| movimentacoes | id, produto_id (FK), tipo (ENTRADA/SAIDA), quantidade, observacao, criado_em |

## Manual de uso rápido
1. **Categorias** → *Nova categoria* (ex.: Periféricos).
2. **Produtos** → *Novo produto*; informe código, categoria, preço e quantidade inicial.
3. **Movimentar** (na lista de produtos) → escolha Entrada ou Saída e a quantidade.
4. O **Painel** mostra os produtos com saldo menor ou igual ao estoque mínimo.

## Publicação gratuita (opcional)
PythonAnywhere (plano gratuito inclui MySQL) ou Render + banco MySQL gerenciado.
Defina as variáveis `DB_*` e `SECRET_KEY` no ambiente da hospedagem.
