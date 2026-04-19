from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()


import subprocess

snowpassvariable = subprocess.check_output(
    "aws secretsmanager get-secret-value --secret-id zeyopass1 --query 'SecretString' --output text | jq -r '.snowpass1'",
    shell=True
).decode('utf-8').strip()



sdf = (
    spark.read.format("snowflake")
    .option("sfURL", "https://pczgrtl-zs98999.snowflakecomputing.com")
    .option("sfAccount", "pczgrtl")
    .option("sfUser", "GOMBHUVANA")
    .option("sfPassword", snowpassvariable )   # this variable holds the password
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "srctab")
    .load()
)


from pyspark.sql.functions import *

aggdf = sdf.groupBy("username").agg(count("ip").alias("ipcnt"))

aggdf.write.mode("overwrite").save("s3://b488/dest/snowoutput")


