# Databricks notebook source
# MAGIC %md
# MAGIC ## here aslo sane read the csv data then check data then load or save into delta format in bronze

# COMMAND ----------

# Read the data 

orders_df= spark.read\
          .format("csv")\
          .option("header","True")\
          .option("inferSchema","True")\
          .load("/Volumes/workspace/default/data/E-commerce/Row_data/olist_orders_dataset.csv")

# COMMAND ----------

# MAGIC %md
# MAGIC ## after succesfully readf data here check the data ,datatypes(schema),count then save into bronze folder as delta format

# COMMAND ----------

orders_df.display()
orders_df.printSchema()
orders_df.count()

# COMMAND ----------

# After check data is okk so write or save the data into bronze folder as a delta format

orders_df.write\
         .format("delta")\
         .mode("overwrite")\
         .save("/Volumes/workspace/default/data/E-commerce/Bronze/orders")