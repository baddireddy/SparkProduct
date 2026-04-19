from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()




s3data = spark.read.load("s3://b488/dest/s3output")

snowdata = spark.read.load("s3://b488/dest/snowoutput")

joindf= s3data.join(snowdata,["username"],"inner")

joindf.show(5)

joindf.write.mode("overwrite").save("s3://b488/dest/masteroutput")


import subprocess

snowpassvariable = subprocess.check_output(
    "aws secretsmanager get-secret-value --secret-id zeyopass1 --query 'SecretString' --output text | jq -r '.snowpass1'",
    shell=True
).decode('utf-8').strip()

(
    joindf.write.format("snowflake")
    .option("sfURL", "https://pczgrtl-zs98999.snowflakecomputing.com")
    .option("sfAccount", "pczgrtl")
    .option("sfUser", "GOMBHUVANA")
    .option("sfPassword", snowpassvariable )   # this variable holds the password
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "mastertab")
    .mode("overwrite")
    .save()
)
