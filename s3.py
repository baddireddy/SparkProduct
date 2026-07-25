

from pyspark import SparkConf, SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.getOrCreate()




df = spark.read.format("parquet").load("s3://zeyob48/src")

from pyspark.sql.functions import *

aggdf = df.groupBy("username").agg(collect_list("score").alias("scores"))

aggdf.write.format("parquet").mode("overwrite").save("s3://zeyob48/dest/scores1")





