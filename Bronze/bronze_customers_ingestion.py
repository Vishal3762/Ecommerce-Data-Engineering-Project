# Databricks notebook source
# MAGIC %md
# MAGIC ## check or read the row data into bronze layaer for convert into delta format 

# COMMAND ----------

customers_df = spark.read \
    .format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("/Volumes/workspace/default/data/E-commerce/Row_data/olist_customers_dataset.csv")

# COMMAND ----------

customers_df.display()
customers_df.printSchema()
customers_df.count()

# COMMAND ----------

# MAGIC %md
# MAGIC ## first read now this store into delta format into broze folder 

# COMMAND ----------

#using this write method to write or save the data into delta format into bronze folder here check the schema count and data then go for bronze folder 

customers_df.write.mode("overwrite").format("delta")\
    .save("/Volumes/workspace/default/data/E-commerce/Bronze/customers")