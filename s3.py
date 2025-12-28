from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

df = spark.read.load("s3://batch479/src")
df.show()
from pyspark.sql.functions import *
aggdf  = df.groupBy("username").agg(count("ip").alias("ipCnt"))
aggdf.show()
aggdf.write.format("parquet").mode("overwrite").save("s3://batch479/dest/s3output")

