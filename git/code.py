from pyspark.sql import SparkSession
from pyspark.sql.functions import col, coalesce

# Create Spark Session
spark = SparkSession.builder \
    .appName("SCD_Type_1") \
    .getOrCreate()

# Existing Dimension Table


####Ths is branch 1

branch= "hello "

dim_df = spark.createDataFrame([
    (101, "Tushar", "Gurgaon"),
    (102, "Rahul", "Delhi")
], ["CustomerID", "Name", "City"])

# Incoming Source Data
src_df = spark.createDataFrame([
    (101, "Tushar", "Bangalore"),  # Updated record
    (103, "Amit", "Mumbai")        # New record
], ["CustomerID", "Name", "City"])

# SCD Type 1 Logic
final_df = (
    dim_df.alias("d")
    .join(src_df.alias("s"), "CustomerID", "full")
    .select(
        col("CustomerID"),
        coalesce(col("s.Name"), col("d.Name")).alias("Name"),
        coalesce(col("s.City"), col("d.City")).alias("City")
    )
)

# Display Result
final_df.show(truncate=False)