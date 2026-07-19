

from pyspark import SparkConf, SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.getOrCreate()

sdf = (
    spark.read.format("snowflake")
    .option("sfURL", "https://tajfnec-hu24006.snowflakecomputing.com")
    .option("sfAccount", "tajfnec")
    .option("sfUser", "thilagazeyo")
    .option("sfPassword", "Zeyobron@usa908" )   # this variable holds the password
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "srctab")
    .load()
)


from pyspark.sql.functions import *


aggdf = sdf.groupBy("username").agg(count("IP").alias("ip_cnt"))


aggdf.write.format("parquet").mode("overwrite").save("s3://zeyob48/dest/ipcount")





