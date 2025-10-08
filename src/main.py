import sys

from pyspark.sql import SparkSession
from pyspark.sql.functions import count

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: mnmcount <arquivo>", file=sys.stderr)
        sys.exit(-1)

    spark = (
        SparkSession.builder.remote("sc://spark-connect:15002")
        .appName("learning-spark")
        .getOrCreate()
    )
    # Obtém o nome do arquivo do conjunto de dados M&M a partir dos argumentos da linha de comando
    mnm_file = f"/opt/spark/work-dir/{sys.argv[1]}"
    # Lê o arquivo para um DataFrame do Spark usando o formato CSV
    # inferindo o esquema e especificando que o arquivo
    # contém um cabeçalho, que fornece nomes de coluna para os campos separados por vírgula.
    mnm_df = (
        spark.read.format("csv")
        .option("header", "true")
        .option("inferSchema", "true")
        .load(mnm_file)
    )
    # Usamos as APIs de alto nível do DataFrame. Note
    # que não usamos RDDs. Como algumas das funções do Spark
    # retornam o mesmo objeto, podemos encadear chamadas de função.
    # 1. Seleciona do DataFrame os campos "State", "Color" e "Count"
    # 2. Como queremos agrupar cada estado e a contagem de cores de M&M,
    # usamos groupBy()
    # 3. Agrega as contagens de todas as cores e agrupa por State e Color
    # 4. Ordena em ordem decrescente com orderBy()
    count_mnm_df = (
        mnm_df.select("State", "Color", "Count")
        .groupBy("State", "Color")
        .agg(count("Count").alias("Total"))
        .orderBy("Total", ascending=False)
    )
    # Mostra as agregações resultantes para todos os estados e cores;
    # uma contagem total de cada cor por estado.
    # Note que show() é uma ação, que acionará a execução da consulta
    # acima.
    count_mnm_df.show(n=60, truncate=False)
    print("Total de Linhas = %d" % (count_mnm_df.count()))

    # Embora o código acima tenha agregado e contado para todos
    # os estados, e se quisermos ver os dados de apenas
    # um estado, por exemplo, CA?
    # 1. Seleciona todas as linhas do DataFrame
    # 2. Filtra apenas o estado da CA
    # 3. Agrupa por State e Color como fizemos acima
    # 4. Agrega as contagens para cada cor
    # 5. Ordena em ordem decrescente com orderBy()
    # Encontra a contagem agregada para a Califórnia filtrando
    ca_count_mnm_df = (
        mnm_df.select("State", "Color", "Count")
        .where(mnm_df.State == "CA")
        .groupBy("State", "Color")
        .agg(count("Count").alias("Total"))
        .orderBy("Total", ascending=False)
    )
    # Mostra a agregação resultante para a Califórnia.
    # Como acima, show() é uma ação que acionará a execução de
    # todo o cálculo.
    ca_count_mnm_df.show(n=10, truncate=False)
    # print("Trabalho concluído; a UI permanecerá ativa por 5 minutos...")
    # time.sleep(300)
    # Para a SparkSession
    spark.stop()
