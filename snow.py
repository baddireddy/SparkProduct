from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("Snowflake Job") \
    .getOrCreate()

# Read data from Snowflake
sdf = (
    spark.read.format("snowflake")
    .option("sfURL", "https://dubcbmw-co71262.snowflakecomputing.com")
    .option("sfAccount", "dubcbmw")
    .option("sfUser", "GOMBHUVANA")
    .option("sfPassword", "Zeyobron@uk908")  # this variable holds the password
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "srctab")
    .load()
)

# Aggregate by username and collect scores
aggdf = sdf.groupBy("username").agg(collect_list("score").alias("Scores"))

# Write aggregated data to S3
aggdf.write.format("parquet").mode("overwrite").save("s3://zeyob50/dest/snowOutput")

# Stop Spark Session
spark.stop()
