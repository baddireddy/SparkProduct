

####################### MASTER  CODE ##########################


from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("FirstServerlessJob").getOrCreate()

s3df = spark.read.load("s3://b488/dest/s3out")


snowldf = spark.read.load("s3://b488/dest/snowout")


joindf = s3df.join(snowldf,["username"],"inner")


joindf.write.mode("overwrite").save("s3://b488/dest/masterout")
