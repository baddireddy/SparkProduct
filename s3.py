from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

from pyspark.sql.functions import *

df = spark.read.parquet("s3://batch479/src/")

aggdf = df.groupby("username").agg(count("ip").alias("cnt"))



aggdf.write.format("parquet").mode("overwrite").save("s3://batch479/src/ipCount")