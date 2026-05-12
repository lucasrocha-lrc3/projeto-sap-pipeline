# Projeto SAP Pipeline

Projeto de engenharia de dados para estudo e prática de ETL, arquitetura de dados e análise a partir de exportações SAP.

O pipeline simula um fluxo corporativo de dados em escala reduzida, incluindo extração, transformação, carga e criação de uma camada analítica em PostgreSQL.

## Objetivo

- Extrair dados de vendas em CSV
- Validar e limpar informações
- Criar novas features de análise
- Carregar dados em uma tabela de staging no PostgreSQL
- Gerar uma tabela analítica de resumo de vendas
- Facilitar consumo por ferramentas como Power BI

## Principais tecnologias

- Python
- pandas
- SQLAlchemy
- PostgreSQL
- dotenv
- Power BI (para visualização externa)

## Pré-requisitos

- Python 3.10+ instalado
- PostgreSQL em execução
- Permissão para criar banco e tabelas no PostgreSQL
- `venv` ou outro ambiente virtual opcional

## Instalação

1. Crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instale as dependências:

```powershell
pip install pandas sqlalchemy python-dotenv psycopg2-binary
```

3. Configure as variáveis de ambiente em um arquivo `.env` na raiz do projeto:

```text
DB_HOST=localhost
DB_PORT=5432
DB_NAME=projeto_sap
DB_USER=postgres
DB_PASSWORD=sua_senha_aqui
```

## Estrutura do projeto

- `config/` - configurações do projeto
- `data/` - arquivos CSV de entrada e exemplos de saída
  - `vendas_sap.csv` - arquivo de vendas SAP usado como fonte principal
  - `resumo_vendas.csv` - exemplo de resumo analítico
- `logs/` - logs de execução
- `scripts/` - scripts Python do pipeline
- `sql/` - consultas e scripts SQL auxiliares
- `.env` - variáveis de conexão com o banco

## Como executar

1. Verifique se o PostgreSQL está disponível e as variáveis de conexão estão corretas.
2. Execute o pipeline principal:

```powershell
python scripts/pipeline.py
```

Esse comando realiza:

- extração dos dados do CSV (`scripts/extract.py`)
- validação e limpeza (`scripts/transform.py`)
- carga na tabela `staging_vendas` (`scripts/load.py`)
- criação da tabela analítica `resumo_vendas` (`scripts/analytics.py`)

## Detalhes do fluxo de dados

1. `scripts/extract.py`
   - lê `data/vendas_sap.csv`
   - valida existência do arquivo
2. `scripts/transform.py`
   - valida colunas esperadas
   - converte `data_venda` em datetime
   - adiciona colunas como `mes` e `classificacao`
   - agrega dados conforme necessidade
3. `scripts/load.py`
   - carrega o DataFrame tratado em PostgreSQL na tabela `staging_vendas`
4. `scripts/analytics.py`
   - lê a tabela de staging
   - calcula o resumo de vendas por região
   - salva o resultado em `resumo_vendas`

## Tabelas no PostgreSQL

- `staging_vendas`: dados de entrada tratados
- `resumo_vendas`: camada analítica de resumo por região

## Dados de exemplo

- `data/vendas_sap.csv`: vendas exportadas do SAP
- `data/resumo_vendas.csv`: exemplo de saída agregada

## Observações

- Se preferir, use `scripts/test_connection.py` para validar a conexão com o banco antes de rodar o pipeline.
- Para adaptar o projeto a outros bancos ou formatos, atualize as configurações em `scripts/load.py` e `scripts/analytics.py`.

## Possíveis melhorias futuras

- adicionar `requirements.txt`
- incluir testes automatizados
- adicionar documentação de modelagem de dados
- criar visualizações Power BI com os dados analíticos
