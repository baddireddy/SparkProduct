import json
import subprocess

from pyspark.sql import SparkSession
from pyspark.sql.functions import collect_list
spark = SparkSession.builder.appName("snowflake-read").getOrCreate()

output = subprocess.check_output(
    ["aws", "secretsmanager", "get-secret-value", "--secret-id", "snowpass", "--output", "json"],
    text=True,
)
response = json.loads(output)
secret = json.loads(response["SecretString"])
snowpwd = secret["snowpass"]

sdf = (
    spark.read.format("snowflake")
    .option("sfURL", "https://dubcbmw-co71262.snowflakecomputing.com")
    .option("sfAccount", "dubcbmw")
    .option("sfUser", "GOMBHUVANA")
    .option("sfPassword", snowpwd)
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "srctab")
    .load()
)

result = sdf.groupBy("username").agg(collect_list("score").alias("scores"))

result.write.mode("overwrite").parquet("s3://zeyonew49/dest/snowOutput")

spark.stop()
