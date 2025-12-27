from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()


df =  spark.read.load("s3://batch479/src/projfinal.parquet")

from  pyspark.sql.functions  import *

aggdf = df.groupby("username").agg(count("ip").alias("cnt"))

aggdf.write.format("parquet").mode("overwrite").save("s3://batch479/dest/ipcount")