from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestApp") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

data = [(1, "Иван", 25), (2, "Мария", 30), (3, "Петър", 35)]
columns = ["id", "name", "age"]

df = spark.createDataFrame(data, columns)

print("Schema на DataFrame:")
df.printSchema()

print("\nСъдържание:")
df.show()

print("\nБрой редове:", df.count())

spark.stop()