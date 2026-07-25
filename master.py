
from pyspark import SparkConf, SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.getOrCreate()


s3df  = spark.read.format("parquet").load("s3://zeyob48/dest/scores1")

snowdf = spark.read.format("parquet").load("s3://zeyob48/dest/ipcount")

joindf = s3df.join(snowdf,["username"],"inner")

joindf.write.format("parquet").mode("overwrite").save("s3://zeyob48/dest/master")



