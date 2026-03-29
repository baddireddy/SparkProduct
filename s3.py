
############# IPLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL


from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

df = spark.read.load("s3://b488/src/projfinal.parquet")

df.show()

from pyspark.sql.functions import *

aggdf = df.groupBy("username").agg(sum("amount").alias("total"))

aggdf.show()

aggdf.write.mode("overwrite").save("s3://b488/dest")




