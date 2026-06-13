# Databricks notebook source
# MAGIC %md
# MAGIC ## order data come into silver and here divided like total sales then monthly etc and store like that 

# COMMAND ----------

# data access or fetch into silver layer 

silver_order_df = spark.read\
                  .format("delta")\
                  .load("/Volumes/workspace/default/data/E-commerce/Silver/orders/")

# COMMAND ----------

# data Acess done now next step to count 

silver_order_df.count()

# Group By fillter
silver_order_df.groupBy("order_status").count().display()

# COMMAND ----------

silver_order_df.display()

# COMMAND ----------

silver_order_df.write.mode("overwrite").format("delta").save("/Volumes/workspace/default/data/E-commerce/Gold/orders_data")