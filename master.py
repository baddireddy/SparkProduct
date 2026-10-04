from pyspark.sql import SparkSession

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("Master Job") \
    .getOrCreate()

# Read S3 output
s3df = spark.read.load("s3://zeyob50/dest/s3Output")

# Read Snowflake output
snowdf = spark.read.load("s3://zeyob50/dest/snowOutput")

# Join the dataframes on username
joindf = s3df.join(snowdf, ["username"], "inner")

# Write joined data to S3
joindf.write.format("parquet").mode("overwrite").save("s3://zeyob50/dest/masterOutput")

# Stop Spark Session
spark.stop()
