# Databricks notebook source
# MAGIC %md
# MAGIC ## The bronze layer data fetch here for transformation apply (bronze delta format data )

# COMMAND ----------

# here fetch the bronze data first 

customer_bronze_df = spark.read\
                     .format("delta")\
                     .load("/Volumes/workspace/default/data/E-commerce/Bronze/customers/") #only give file name not gives all path like part-0001 

# COMMAND ----------


# read the paraquet data 
customer_bronze_df.display()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Read the successfully data now check count and then changes null vlaues and all things here 

# COMMAND ----------

#with null values check count first 
customer_bronze_df.count()

# After the null remove check count 
customer_bronze_df.dropDuplicates().count()

# COMMAND ----------

# here changes for apply some transformation on city the first word of each capital for better data 

from pyspark.sql.functions import col, initcap, trim

customers_clean_df = customer_bronze_df.withColumn(
    "customer_city",
    initcap(trim(col("customer_city")))
)
customers_clean_df.display()


# COMMAND ----------

customers_clean_df.write\
                  .mode("overwrite")\
                  .format("delta")\
                   .save("/Volumes/workspace/default/data/E-commerce/Silver/customers")