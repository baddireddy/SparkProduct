from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

import   os,sys,subprocess,json
secret= subprocess.getoutput("aws   secretsmanager get-secret-value --secret-id snowsecret --query SecretString --output text")
snowpassword =  json.loads(secret)["snowpass"]


sdf = (
    spark.read.format("snowflake")
    .option("sfURL", "https://zklaofq-ub28057.snowflakecomputing.com")
    .option("sfAccount", "zklaofq")
    .option("sfUser", "GOMBHUVANA")
    .option("sfPassword", snowpassword )
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "srctab")
    .load()
)

from pyspark.sql.functions import *

aggdf = sdf.groupby("username").agg(collect_list("score").alias("scores"))

aggdf.write.format("parquet").mode("overwrite").save("s3://batch479/dest/snowOutput")

