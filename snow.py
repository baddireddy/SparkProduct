


####################### SNOW ########################
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

sdf = (
    spark.read.format("snowflake")
    .option("sfURL", "https://pczgrtl-zs98999.snowflakecomputing.com")
    .option("sfAccount", "pczgrtl")
    .option("sfUser", "GOMBHUVANA")
    .option("sfPassword", "Zeyobron@usa908" )
    .option("sfDatabase", "zeyodb")
    .option("sfSchema", "zeyoschema")
    .option("sfRole", "ACCOUNTADMIN")
    .option("sfWarehouse", "COMPUTE_WH")
    .option("dbtable", "srctab")
    .load()
)

sdf.show()

from pyspark.sql.functions import  *
aggdf = sdf.groupBy("username").agg(count("ip").alias("ipcnt"))
aggdf.write.mode("overwrite").save("s3://b488/dest/snowout")
