from pyspark.sql import SparkSession

# Crée une session Spark
spark = SparkSession.builder \
    .appName("LineCount") \
    .getOrCreate()

# Chemin du fichier d'entrée et sortie
input_path = "/exercices/logs/access_log.txt"
output_path = "/exercices/output_spark_linecount"

# Lire le fichier texte
lines = spark.read.text(input_path)

# Compter le nombre de lignes
line_count = lines.count()

# Sauvegarder le résultat dans HDFS
result_rdd = spark.sparkContext.parallelize([f"total {line_count}"])
result_rdd.saveAsTextFile(output_path)

print(f"Nombre total de lignes : {line_count}")

# Arrêter Spark
spark.stop()
