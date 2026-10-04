from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("S3 Code Backup") \
    .getOrCreate()

# Read data from S3
df = spark.read.load("s3://zeyob50/src")

# Aggregate by username and count IPs
aggdf = df.groupBy("username").agg(count("ip").alias("cnt"))

# Write aggregated data to S3
aggdf.write.format("parquet").mode("overwrite").save("s3://zeyob50/dest/s3Output")

# Stop Spark Session
spark.stop()
