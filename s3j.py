
##################### S3  JOB #####################
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

df = spark.read.load("s3://b488/src/proj.parquet")

df.show()

from  pyspark.sql.functions  import   *

aggdf = df.groupBy("username").agg(collect_list("score").alias("scores"))

aggdf.show()

aggdf.write.mode("overwrite").save("s3://b488/dest/s3out")
