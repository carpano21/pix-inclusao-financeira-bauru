O Pix chegou para todo mundo?

Um mapa da inclusão financeira na região de Bauru
Projeto de Business Intelligence que analisa, com dados públicos, se o Pix democratizou os pagamentos nos 19 municípios da Região Geográfica Imediata de Bauru (SP) — ou se as cidades menores continuam para trás.

Status: em construção (início em dezembro de 2026)

A pergunta
O Pix é o meio de pagamento mais usado do Brasil. Mas ele chegou com a mesma força em Bauru e em Borebi? Em Lençóis Paulista e em Balbinos? Este projeto cruza dados do Banco Central e do IBGE para responder, município a município, onde a inclusão financeira digital avançou e onde ela ainda não chegou.
Fontes de dados (100% públicas)

Fonte

O que fornece
Banco Central — Estatísticas do Pix
Transações Pix por município, mês a mês, por pessoa física e jurídica
IBGE — SIDRA
População estimada e PIB municipal
Banco Central — ESTBAN
Agências, operações de crédito e depósitos por município
Nenhum dado interno de instituição financeira é utilizado.
Perguntas que o projeto responde
Qual município mais usa Pix por habitante, e qual menos usa?
Bauru concentra o Pix da região ou as cidades menores estão alcançando?
Onde o Pix recebido por empresas mais cresce?
Município que perdeu agência bancária compensou com Pix ou ficou descoberto?
Existe relação entre PIB per capita e uso de Pix por habitante?
Quais são as cidades financeiramente “invisíveis” da região?
Tecnologias
Databricks — notebooks, SQL e arquitetura lakehouse (bronze, prata e ouro)
Python — coleta das APIs públicas
Power BI — dashboard final com mapa da região
Git e GitHub — versionamento e documentação
Estrutura do repositório
pix-inclusao-financeira-bauru/
├── README.md
├── dados/
│   ├── brutos/          # arquivos originais das fontes
│   └── tratados/        # bases limpas e prontas para análise
├── notebooks/           # coleta e tratamento no Databricks
├── sql/                 # consultas da camada ouro
├── dashboard/           # arquivo e imagens do Power BI
└── docs/                # dicionário de dados e metodologia
Metodologia e limitações
O município do Pix é o do domicílio da conta, não necessariamente onde a compra aconteceu.
As comparações principais são por habitante, para não favorecer cidades grandes.
O PIB municipal é publicado com defasagem; o ano utilizado será declarado.
Correlação não é causa: o projeto descreve padrões e levanta hipóteses.
Autor
Nicolas Gustavo — Assistente de BI, estudante de Ciências Econômicas, Bauru/SP.
LinkedIn
