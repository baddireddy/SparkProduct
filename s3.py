from pyspark.sql import SparkSession
from pyspark.sql.functions import count

spark = SparkSession.builder.appName("s3-username-ip-count").getOrCreate()

df = spark.read.parquet("s3://zeyonew49/src/")

result = df.groupBy("username").agg(count("ip").alias("cnt"))

result.write.mode("overwrite").parquet("s3://zeyonew49/dest/s3Output")

spark.stop()
