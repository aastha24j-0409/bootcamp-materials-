# Day 27 - PySpark Sales Analysis

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, avg, max, min

# -------------------------------------
# Create Spark Session
# -------------------------------------

spark = SparkSession.builder \
    .appName("Sales Analysis") \
    .getOrCreate()

# -------------------------------------
# Sample Sales Data
# -------------------------------------

data = [
    (101, "Laptop", "Electronics", 1200),
    (102, "Phone", "Electronics", 800),
    (103, "Desk", "Furniture", 350),
    (104, "Chair", "Furniture", 150),
    (105, "Tablet", "Electronics", 600),
    (106, "Bookshelf", "Furniture", 450)
]

df = spark.createDataFrame(
    data,
    ["ProductID", "Product", "Category", "Sales"]
)

print("Original Sales Data")
df.show()

# -------------------------------------
# Total Sales
# -------------------------------------

print("Total Sales")

df.select(sum("Sales").alias("Total Sales")).show()

# -------------------------------------
# Average Sales
# -------------------------------------

print("Average Sales")

df.select(avg("Sales").alias("Average Sales")).show()

# -------------------------------------
# Maximum Sale
# -------------------------------------

print("Highest Sale")

df.select(max("Sales").alias("Highest Sale")).show()

# -------------------------------------
# Minimum Sale
# -------------------------------------

print("Lowest Sale")

df.select(min("Sales").alias("Lowest Sale")).show()

# -------------------------------------
# Sales by Category
# -------------------------------------

print("Sales by Category")

df.groupBy("Category") \
  .agg(
      sum("Sales").alias("Total Sales"),
      avg("Sales").alias("Average Sales")
  ) \
  .show()

# -------------------------------------
# High Value Products
# -------------------------------------

print("Products with Sales Greater Than 700")

df.filter(col("Sales") > 700).show()

# -------------------------------------
# Sort by Sales
# -------------------------------------

print("Products Sorted by Sales")

df.orderBy(col("Sales").desc()).show()

# -------------------------------------
# Stop Spark
# -------------------------------------

spark.stop()
