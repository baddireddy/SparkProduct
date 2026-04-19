from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()
df = spark.read.load("s3://b488/src/")

df.show()

from pyspark.sql.functions import *

aggdf = df.groupBy("username").agg(collect_list("score").alias("scores"))

aggdf.show()


# map,filters,withColumn,joins,windowing function

aggdf.write.mode("overwrite").save("s3://b488/dest/s3output")



