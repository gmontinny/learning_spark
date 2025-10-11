# Airflow Data Lake Project

Projeto completo de Data Lake com Apache Airflow orquestrando Kafka, Spark, MinIO, StarRocks e Superset.

## 🚀 Stack de Tecnologias

- **Apache Airflow** - Orquestração de workflows
- **Apache Kafka** - Streaming de dados
- **Apache Spark** - Processamento distribuído
- **MinIO** - Object Storage (S3-compatible)
- **StarRocks** - Data Warehouse
- **Apache Superset** - Visualização de dados
- **PostgreSQL** - Banco de dados do Airflow
- **Redis** - Message broker para Celery

## 📋 Pré-requisitos

- Docker e Docker Compose
- 4GB+ de RAM disponível
- Portas: 8080 (Airflow), 9000-9001 (MinIO), 8088 (Superset), 8030 (StarRocks)

## ⚡ Quick Start

```bash
# Setup automatizado
chmod +x setup-airflow.sh
./setup-airflow.sh

# OU comandos manuais
make init
make up
```

## 🎯 Acessos

| Serviço | URL | Credenciais |
|---------|-----|-------------|
| **Airflow** | http://localhost:8080 | airflow/airflow |
| **MinIO** | http://localhost:9001 | minioadmin/minioadmin |
| **Superset** | http://localhost:8088 | admin/admin |
| **StarRocks** | http://localhost:8030 | - |

## 📝 Comandos

```bash
make up        # Iniciar serviços
make down      # Parar serviços
make init      # Inicializar Airflow
make logs      # Ver logs
make restart   # Reiniciar
make browse    # Abrir Airflow UI
```

## 🔧 Configuração de IDEs

### VS Code

1. **Instalar extensão Dev Containers**
2. **Abrir projeto no container:**
   - `Ctrl+Shift+P` → "Dev Containers: Reopen in Container"
   - Ou clique no ícone de container no canto inferior esquerdo

3. **Configuração automática:**
   - Workspace: `/opt/airflow/dags`
   - Python: `/opt/airflow/dags/.venv/bin/python`
   - Extensões: Python, Pylance, Ruff, Docker

### PyCharm Professional

1. **Configurar Docker Compose:**
   - File → Settings → Build → Docker
   - Add Docker server (local)

2. **Configurar Remote Interpreter:**
   - File → Settings → Project → Python Interpreter
   - Add Interpreter → Docker Compose
   - Service: `airflow-worker`
   - Python path: `/usr/local/bin/python`

3. **Configurar Run Configuration:**
   - Run → Edit Configurations
   - Add Docker Compose
   - Compose file: `docker-compose-airflow.yml`

### IntelliJ IDEA

1. **Plugin Docker:**
   - File → Settings → Plugins → Docker

2. **Configurar Docker:**
   - File → Settings → Build → Docker
   - Connect to Docker daemon

3. **Run Configuration:**
   - Run → Edit Configurations → Docker Compose
   - Compose file: `docker-compose-airflow.yml`

### Cursor/Windsurf

1. **Abrir projeto**
2. **Configurar Python interpreter:**
   - Command Palette → "Python: Select Interpreter"
   - Enter path: `/opt/airflow/dags/.venv/bin/python`

3. **Terminal integrado:**
   - Conecta automaticamente ao container `dev`

### Configuração Manual (Qualquer IDE)

1. **Conectar ao container dev:**
```bash
docker exec -it dev bash
```

2. **Configurar Python path:**
```
/opt/airflow/dags/.venv/bin/python
```

3. **Workspace directory:**
```
/opt/airflow/dags
```

## 📁 Estrutura do Projeto

```
airflow_datalake/
├── .devcontainer/           # Configuração DevContainer
│   ├── devcontainer.json
│   └── Dockerfile
├── dags/                    # DAGs do Airflow
│   └── data_pipeline_example.py
├── logs/                    # Logs do Airflow
├── plugins/                 # Plugins customizados
├── config/                  # Configurações
│   └── airflow.cfg
├── data/                    # Dados de exemplo
├── spark-connect/           # Configuração Spark
├── minio_data/             # Storage MinIO
├── docker-compose-airflow.yml
├── .env                    # Variáveis de ambiente
├── Makefile               # Comandos úteis
└── setup-airflow.sh       # Setup automatizado
```

## 📊 DAGs Incluídas

### `data_pipeline_example.py`
- ✅ Teste Kafka connectivity
- ✅ Teste MinIO connection
- ✅ Processamento Spark Connect
- ✅ Health check StarRocks

### `pyspark_demo.py`
- ✅ Demonstração PySpark funcionando
- ✅ Criação de DataFrame
- ✅ Operações básicas Spark

## 🔗 Integrações Configuradas

| Tecnologia | Endpoint | Configuração |
|------------|----------|-------------|
| **Kafka** | `kafka:9093` | Bootstrap servers |
| **Schema Registry** | `http://schema-registry:8081` | Confluent |
| **Spark Connect** | `sc://spark-connect:15002` | Remote Spark |
| **MinIO** | `http://minio:9000` | S3-compatible |
| **StarRocks FE** | `starrocks-fe-0:9030` | Frontend |
| **StarRocks BE** | `starrocks-be-0:8040` | Backend |

## 🔧 Dependências Instaladas

O Airflow inclui automaticamente:
- **PySpark 3.5.0** - Para Spark Connect
- **Kafka-Python 2.0.2** - Para integração Kafka
- **MinIO 7.2.0** - Para object storage
- **Providers** - Apache Spark, Kafka, PostgreSQL, Redis

## 🐛 Troubleshooting

### Problemas Comuns

**Worker não iniciado:**
```bash
docker-compose -f docker-compose-airflow.yml up -d airflow-worker
```

**DAGs não aparecem:**
```bash
# Ativar DAG
docker-compose -f docker-compose-airflow.yml exec airflow-webserver airflow dags unpause <dag_id>
```

**Erro PySpark/dependências:**
```bash
# Recriar containers
docker-compose -f docker-compose-airflow.yml down
docker-compose -f docker-compose-airflow.yml up -d
```

**Permissões (Linux/Mac):**
```bash
sudo chown -R 50000:0 logs/ dags/ plugins/
```

**Verificar logs:**
```bash
make logs
# ou específico:
docker-compose -f docker-compose-airflow.yml logs airflow-scheduler
```

**Status dos containers:**
```bash
docker-compose -f docker-compose-airflow.yml ps
```

### Performance

**Recursos mínimos:**
- RAM: 4GB
- CPU: 2 cores
- Disk: 10GB

**Monitoramento:**
```bash
docker stats
```

## 🚀 Desenvolvimento

1. **Criar DAGs:** Adicione arquivos Python em `dags/`
2. **Ativar DAGs:** Use UI ou `airflow dags unpause <dag_id>`
3. **Executar manualmente:** `airflow dags trigger <dag_id>`
4. **Configurar Connections:** Use Airflow UI → Admin → Connections
5. **Plugins customizados:** Adicione em `plugins/`
6. **Logs:** Monitore em `logs/` ou via UI
7. **Testes:** Execute `make unit-tests`

### Comandos Úteis

```bash
# Listar DAGs
docker-compose -f docker-compose-airflow.yml exec airflow-webserver airflow dags list

# Executar DAG
docker-compose -f docker-compose-airflow.yml exec airflow-webserver airflow dags trigger <dag_id>

# Ver status de execução
docker-compose -f docker-compose-airflow.yml exec airflow-webserver airflow dags state <dag_id> <execution_date>
```

## 📚 Próximos Passos

- [ ] Implementar pipelines específicos
- [ ] Configurar alertas e monitoramento
- [ ] Integrar com CI/CD
- [ ] Adicionar testes automatizados
- [ ] Configurar backup e recovery