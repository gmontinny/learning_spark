## Learning Spark – Ambiente de Desenvolvimento Local com Dev Container, Spark Connect, Kafka, MinIO e Superset

Este repositório fornece um laboratório de desenvolvimento Spark local pronto para ser executado usando um Dev Container, Docker Compose e Spark Connect. Inclui Kafka, Schema Registry, MinIO (armazenamento compatível com S3), Spark Connect e, opcionalmente, StarRocks + Superset para análise e visualização.

### Pré-requisitos
- **Docker** e **Docker Compose** (Docker Desktop no macOS/Windows)
- Opção A (recomendado): **VS Code** + extensão **Dev Containers**
- Opção B: **PyCharm Professional** (suporte nativo a Dev Containers)
- Opção C: Qualquer editor + terminal (use `docker compose` diretamente)

Nenhuma instalação de Python/Java é necessária no nível do host. O contêiner de desenvolvimento inclui Python (com `uv`) e ferramentas do Spark.

### Clone o repositório
```bash
git clone https://github.com/<sua-org>/learning_spark.git
cd learning_spark
```

### Variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis (usadas por `docker-compose.yml`):

```env
# MinIO
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin

# Endpoints dentro do contêiner (usados pelo contêiner de desenvolvimento)
KAFKA_BROKERS=kafka:9093
KAFKA_SCHEMA_REGISTRY=http://schema-registry:8081
```

Notas:
- Do host, o Kafka é exposto em `localhost:9092`. Dentro dos contêineres, use `kafka:9093` (conforme pré-configurado).
- O Schema Registry está em `http://localhost:8081` do host; dentro dos contêineres, use `http://schema-registry:8081`.

---

## Início rápido

### Opção A: Abrir no Dev Container (VS Code)
1. Abra o repositório no VS Code.
2. Execute: “Reabrir no Contêiner”. O VS Code irá construir o `.devcontainer/Dockerfile` e iniciar os serviços.
3. Se os serviços não iniciarem automaticamente, execute:
   ```bash
   docker compose up -d
   ```
4. Teste o spark connect executando:
   ```
   make run_spark
   ou
   python src/main.py data/mnm_dataset.csv
   ```

### Opção B: Abrir no Dev Container (PyCharm Professional)
1. Abra o repositório no PyCharm Professional.
2. O PyCharm detectará automaticamente o `devcontainer.json` e oferecerá para abrir no contêiner.
3. Aceite a configuração do Dev Container. O PyCharm construirá o ambiente automaticamente.
4. Configure o interpretador Python para usar `/workspace/.venv/bin/python` dentro do contêiner.
5. Execute o script principal através do PyCharm ou terminal integrado:
   ```bash
   python src/main.py data/mm_dataset.csv
   ```

### Opção C: Local-first com uv (sem Docker/Dev Containers)
Se você prefere uma configuração local mínima sem Docker:

**Pré-requisitos:**
- Python 3.9+
- Gerenciador de pacotes `uv`
- Apache Spark local (opcional se você executa apenas PySpark básico sem conectores externos)

**Instale o uv:**
```bash
# macOS (Homebrew)
brew install uv

# Ou instalador universal
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Configuração:**
```bash
# Instale todas as dependências do Python (incluindo pyspark)
uv sync

# Adicione um pacote posteriormente
uv add some-package

# Atualize todos os pacotes
uv lock --upgrade && uv sync
```

**Instalação local do Spark (recomendado):**
```bash
# macOS (Homebrew)
brew install apache-spark

# Ou instalação manual:
# 1) Baixe de https://spark.apache.org/downloads.html
# 2) Extraia e defina as variáveis de ambiente:
export SPARK_HOME="/path/to/spark"
export PATH="$SPARK_HOME/bin:$PATH"
```

Verifique:
```bash
spark-shell --version
pyspark --version
```

**Execute os exemplos:**
```bash
# Inicie os serviços de dados opcionais apenas se precisar deles
make up

# Execute scripts locais
uv run python src/main.py data/mnm_dataset.py
```

**Nota**: `uv` gerencia automaticamente o ambiente virtual - não há necessidade de ativar/desativar manualmente!

### Opção D: Executar apenas com o Docker Compose
```bash
docker compose up -d
```

Se você deseja um shell de desenvolvimento interativo com os arquivos do projeto montados e `uv` disponível:
```bash
docker compose run --rm dev bash
uv sync
```

---

## Serviços e URLs

- **Spark Connect**: `sc://spark-connect:15002` (dentro dos contêineres)
  - Spark UI (host): `http://localhost:4040` (pode incrementar para 4041-4045 para vários aplicativos)
- **Kafka**: `localhost:9092` (host), `kafka:9093` (dentro dos contêineres)
- **Schema Registry**: `http://localhost:8081` (host), `http://schema-registry:8081` (dentro dos contêineres)
- **MinIO**: Console `http://localhost:9001`, API `http://localhost:9000`
  - Credenciais do `.env` (padrão: `minioadmin` / `minioadmin`)
- **Superset**: `http://localhost:8088` (usuário/senha criados no início do contêiner: `admin` / `admin`)
- **StarRocks** (opcional):
  - FE HTTP: `http://localhost:8030`  | Porta de consulta FE: `9030`
  - BE Web: `http://localhost:8040`

O Spark tem acesso S3/MinIO pré-configurado via `spark-connect/conf/core-site.xml` e `spark-connect/conf/spark-defaults.conf`.

---

## Tarefas comuns

Usando os alvos do `Makefile` fornecidos:

```bash
# Inicie todos os contêineres em segundo plano
make up

# Pare todos os contêineres
make down

# Reconstrua as imagens e reinicie
make rebuild

# Acompanhe os logs
make logs

# Abra a Spark UI no navegador
make browse
```

---

## Dados e conectores

- Dados de amostra locais: `data/mm_dataset.csv`
- JARs carregados pelo Spark Connect via `--packages` (veja `docker-compose.yml`):
  - Kafka: `org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.1`, `kafka-clients`
  - S3/MinIO: `org.apache.hadoop:hadoop-aws:3.3.6`, `aws-java-sdk-bundle`
  - JDBC: `com.mysql:mysql-connector-j:8.0.33`

---

## Solução de problemas

- **Erro "KAFKA_PROCESS_ROLES is required"**: Este erro foi corrigido na configuração do Kafka. Se ainda ocorrer, execute `docker compose down` e `docker compose up -d` para recriar os contêineres.

- “Classe não encontrada” para conectores: verifique se o Docker baixou as imagens com sucesso e se o contêiner do Spark Connect está em execução. A lista `--packages` é definida em `docker-compose.yml` no serviço `spark-connect`.
- Erros de autenticação S3/MinIO: verifique as credenciais do `.env` e se as configurações `spark.hadoop.fs.s3a.*` estão presentes (veja `spark-connect/conf/*`).
- Conectividade com o Kafka: do host, use `localhost:9092`; de contêineres, use `kafka:9093`.
- Spark UI não visível: confirme se as portas `4040-4045` estão expostas e se nenhum outro aplicativo as está usando.

---

## Estrutura do projeto (selecionada)

```
├─ .devcontainer/
│  ├─ devcontainer.json
│  └─ Dockerfile
├─ docker-compose.yml
├─ spark-connect/
│  ├─ Dockerfile
│  └─ conf/
│     ├─ core-site.xml
│     └─ spark-defaults.conf
├─ src/
│  ├─ main.py
├─ data/mm_dataset.csv
├─ pyproject.toml
├─ uv.lock
└─ Makefile
```

---

## Compatibilidade com IDEs

### PyCharm Professional
O projeto está totalmente configurado para PyCharm Professional:
- `devcontainer.json` inclui customizações específicas para JetBrains
- Suporte nativo a Dev Containers no PyCharm 2023.1+
- Configuração automática do interpretador Python
- Integração com `uv` para gerenciamento de dependências

### VS Code
Compatibilidade completa com VS Code através da extensão Dev Containers:
- Configuração automática do ambiente
- Extensões Python pré-configuradas
- Terminal integrado com ambiente ativado

### Outros IDEs
Para outros editores, use a Opção D (Docker Compose) e configure manualmente o interpretador Python para apontar para `/workspace/.venv/bin/python` dentro do contêiner.
