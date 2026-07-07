from pyspark.sql import SparkSession

spark = (
    SparkSession.builder.appName("testing").remote("sc://localhost:15002").getOrCreate()
)

df = spark.read.csv("s3a://bucket1/weather.csv")

# Save results
print(df.head())
spark.stop()
