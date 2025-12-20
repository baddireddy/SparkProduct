from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

df = spark.range(10)
df.show()


df = spark.read.parquet("s3://batch479/src/")

df.show()

df.write.mode("overwrite").save("s3://batch479/dest/s3Output")

# trigger github action again
# trigger github action again
