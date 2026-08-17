# Zed Magic Strings
# %% Imports and Session
import matplotlib.pyplot as plt
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder.appName("testing").remote("sc://localhost:15002").getOrCreate()
)

# %% Code Example

df = spark.read.csv("s3a://bucket1/weather.csv", header=True, inferSchema=True)

df_bhm = df.where(df["Station_Code"] == "BHM").toPandas()

dates = df_bhm["Date_Full"].to_list()
temps = df_bhm["Data_Temperature_Avg Temp"].to_list()

plt.plot(dates, temps)
plt.show()
# print("Saved plot to output.png")

spark.stop()
