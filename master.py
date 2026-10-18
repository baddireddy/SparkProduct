from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder.appName("master-join").getOrCreate()

api_df = spark.read.parquet("s3://zeyonew49/dest/apiOutput/")
s3_df = spark.read.parquet("s3://zeyonew49/dest/s3Output/")
snow_df = spark.read.parquet("s3://zeyonew49/dest/snowOutput/")

# api_df is tiny (1000 rows) and s3_df / snow_df have one row per username, so each
# join result stays <= 1000 rows. Broadcasting the small side avoids shuffling and
# sorting the larger s3 / snow tables.
api_s3_df = broadcast(api_df).join(s3_df, "username", "inner")
result = broadcast(api_s3_df).join(snow_df, "username", "inner")

result.write.mode("overwrite").parquet("s3://zeyonew49/dest/masterOutput")

spark.stop()
