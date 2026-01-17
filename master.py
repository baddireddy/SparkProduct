from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()


s3job = spark.read.load("s3://batch479/dest/s3Output")

snowjob= spark.read.load("s3://batch479/dest/snowOutput")

joindf = s3job.join(snowjob,["username"],"inner")

joindf.write.format("parquet").mode("overwrite").save("s3://batch479/dest/masterOutput")