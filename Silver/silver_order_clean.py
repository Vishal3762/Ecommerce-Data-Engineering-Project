# Databricks notebook source
# MAGIC %md
# MAGIC ## here clean the order files here data comes into bronze layer with delta format first read then clean 
# MAGIC

# COMMAND ----------

# data fetch into bronze files to silver here data clean 

order_bronze_df = spark.read\
                  .format("delta")\
                  .load("/Volumes/workspace/default/data/E-commerce/Bronze/orders")
                             


# COMMAND ----------

# see the data first
display(order_bronze_df)


# COMMAND ----------

# checks data schema and count 

order_bronze_df.printSchema()
order_bronze_df.count()


# COMMAND ----------

order_bronze_df.dropDuplicates().count()



# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## check the how many colums null value exist and aslo count

# COMMAND ----------

from pyspark.sql.functions import col, count, when

order_bronze_df.select([
    count(when(col(c).isNull(), c)).alias(c)
    for c in order_bronze_df.columns
]).show()

# COMMAND ----------

# check group by clause here we understand delivery pending complate orders 

order_bronze_df.groupBy("order_status").count().display()

# COMMAND ----------



# COMMAND ----------

# MAGIC %md
# MAGIC ## clean the date format simple like date and time only 

# COMMAND ----------

from pyspark.sql.functions import date_format

order_clean_df = order_bronze_df \
    .withColumn(
        "order_purchase_time",
        date_format("order_purchase_timestamp", "yyyy-MM-dd HH:mm")
    ) \
    .withColumn(
        "order_approved_time",
        date_format("order_approved_at", "yyyy-MM-dd HH:mm")
    ) \
    .withColumn(
        "order_carrier_time",
        date_format("order_delivered_carrier_date", "yyyy-MM-dd HH:mm")
    ) \
    .withColumn(
        "order_goto_customer_time",
        date_format("order_delivered_customer_date", "yyyy-MM-dd HH:mm")
    ) \
    .withColumn(
        "order_estimated_date",
        date_format("order_estimated_delivery_date", "yyyy-MM-dd")
    )

order_clean_df.display()

# COMMAND ----------

# times changes and format is good so now old timestamp cloumn can remove 

order_clean_df = order_clean_df.drop(

      "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
)
order_clean_df.display()

# COMMAND ----------

order_clean_df.write\
     .mode("overwrite")\
     .format("delta")\
     .save("/Volumes/workspace/default/data/E-commerce/Silver/orders")