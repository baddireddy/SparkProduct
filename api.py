import urllib.request
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("RandomUserAPI").getOrCreate()

url = "https://randomuser.me/api/0.8/?results=1000"

with urllib.request.urlopen(url, timeout=60) as resp:
    data = resp.read().decode("utf-8")

rdd = spark.sparkContext.parallelize([data])

df = spark.read.json(rdd)

result_df = (
    df.selectExpr("explode(results) as result", "nationality", "version")
      .selectExpr(
          "regexp_replace(result.user.username, '[0-9]', '') as username",
          "nationality",
          "version",
      )
)

result_df.printSchema()
result_df.show(truncate=False)

result_df.write.mode("overwrite").parquet("s3://zeyonew49/dest/apiOutput")

spark.stop()
