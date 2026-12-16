# Dicionário CNAE — auditoria e correção

Data: 16/12/2026. Repositório auditado: Atendo-Sistemas/Dicionario-CNAE-BRASIL--2.0.
Nenhum código do repositório original foi executado; os arquivos foram lidos como dados
e analisados com scripts próprios. A correção foi gerada em pasta separada, sem alterar
o repositório no GitHub.

## O que a auditoria encontrou no original

- O README anunciava 10.483 termos, 1.441 CNAEs únicos, 85 grupos e 152 classes.
  A hierarquia oficial tem 283 grupos e 671 classes (IBGE, consulta em 16/12/2026).
- Os arquivos misturam duas gerações de dados: `dicionario_cnae.csv` tem 7.194 linhas
  e 755 códigos; `dicionario_cnae_completo.csv` tem 10.483 linhas e 1.441 códigos.
- Dos 1.441 códigos do arquivo completo, 253 não existem na tabela atual do IBGE
  (1.332 subclasses) e 144 subclasses oficiais ficaram de fora.
- Há 2.845 linhas duplicadas (termo + código + tipo) no arquivo completo.
- Descrição do CNAE vazia em 9.139 de 10.483 linhas; grupo e classe vazios em 8.601.
- Os "sinônimos" são 276 linhas com apenas 10 palavras únicas
  (venda, negócio, produção, manufatura, mineração, lavra, frete, logística, edificação, obra).
- Buscas prometidas nos exemplos falhavam: advocacia, salão de beleza, oficina mecânica,
  clínica médica, construção civil, desenvolvimento de software, farmácia, academia e
  pet shop retornavam zero resultados.
- O SQL declarava compatibilidade com PostgreSQL, mas usa sintaxe exclusiva do MySQL
  e insere texto vazio em coluna DATETIME. Os exemplos de consulta usam tabela e coluna
  inexistentes. A pasta de testes só contém relatórios, sem scripts de validação.

## O que foi corrigido nesta base

Fonte oficial: API de subclasses CNAE do IBGE (1.332 subclasses, 21 seções,
87 divisões, 283 grupos, 671 classes), consultada em 16/12/2026.

- `cnaes.csv` — 1.332 subclasses com descrição e hierarquia completa preenchidas.
- `termos.csv` — 10.240 termos sem duplicados (termo + código), tipos normalizados:
  1.332 nomes oficiais, 8.613 palavras-chave extraídas das descrições oficiais,
  283 sinônimos de segmento curados e 12 sinônimos reaproveitados do original.
  Todo termo tem versão normalizada (minúsculas, sem acento) para busca.
- `sinonimos_segmento.csv` — 193 segmentos de mercado mapeados para CNAEs,
  ex.: padaria → 4721102, 1091102, 1091101; advocacia → 6911701;
  farmácia → 4771701, 4771702; salão de beleza → 9602501; academia → 9313100.
  Todos os códigos foram validados contra a tabela do IBGE.
- `dicionario_cnae_mysql.sql` — schema MySQL/MariaDB válido (utf8mb4), tabelas
  `cnae_cadastro` e `dicionario_cnae` com chave estrangeira e índices, pronto para
  importar no cPanel/phpMyAdmin.
- `dicionario_cnae.json` — base completa em JSON.
- `exemplo_busca.py` — demonstração da lógica de busca por segmento, incluindo
  tolerância a erro de digitação ("padaira" encontra padaria).

Verificação de integridade: 1.332 CNAEs, 10.240 termos, 0 termos órfãos,
0 CNAEs sem termos, 0 duplicados.

## Observações para o projeto de pesquisa

- Não existe mais CNAE específico de e-commerce/loja virtual na tabela atual;
  empresas de comércio eletrônico usam o CNAE do produto vendido.
- A camada de segmentos é um ponto de partida curado (193 segmentos). Ela deve
  crescer com os termos reais que os usuários digitarem na pesquisa — vale registrar
  buscas sem resultado para alimentar o dicionário.
- Antes de publicar no GitHub ou importar no servidor, revisar os mapeamentos de
  segmento com alguém do negócio, pois alguns segmentos abrangem mais de um CNAE
  (ex.: padaria pode ser revenda, produção própria ou indústria).
