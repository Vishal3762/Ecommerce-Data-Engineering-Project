# Databricks notebook source
# MAGIC %md
# MAGIC ## add the gold full all data here and perform combine common operation here 

# COMMAND ----------

#fetch the combine data file here 

gold_order_summery_df = spark.read.format("delta").load("/Volumes/workspace/default/data/E-commerce/Gold/all_combine_data/")

# COMMAND ----------

from pyspark.sql.functions import *

display(
    gold_order_summery_df.groupBy(
        "payment_type"
    ).sum("payment_value")
)


# COMMAND ----------

gold_order_summery_df.select("payment_installments")