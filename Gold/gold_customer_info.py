# Databricks notebook source
# MAGIC %md
# MAGIC ## this is final and business logic here(gold) here data comes in silver layer 
# MAGIC

# COMMAND ----------

silver_custmor_df = spark.read\
                    .format("delta")\
                    .load("/Volumes/workspace/default/data/E-commerce/Silver/customers/")

# COMMAND ----------

# MAGIC %md
# MAGIC ## data comes into silver layer here write the business logic 
# MAGIC

# COMMAND ----------

custmor_city_df = silver_custmor_df.groupBy("customer_city").count()
custmor_city_df.display()

# COMMAND ----------

from pyspark.sql.functions import col

custmor_city_df.filter(
    col("count") > 1000
).display()

# COMMAND ----------

from pyspark.sql.functions import col


custmor_city_df.filter(col("count")<20).display()
display(
    custmor_city_df
    .orderBy(col("count").asc())
    .limit(10)
)

# COMMAND ----------

custmor_city_df.write.mode("overwrite").format("delta").save("/Volumes/workspace/default/data/E-commerce/Gold/customer_city")