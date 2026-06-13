# Databricks notebook source
# MAGIC %md
# MAGIC ## here aslo same the row data fetch and store into bronze with check schema count etc 

# COMMAND ----------

# the products csv file data fetch here and then check all things are goos then move forword to bronze folder as a delta table format 

products_df = spark.read\
              .format("csv")\
              .option("header","True")\
              .option("inferSchema","True")\
             .load("/Volumes/workspace/default/data/E-commerce/Row_data/olist_products_dataset.csv")
                  
                  

# COMMAND ----------

# MAGIC %md
# MAGIC fetch the data succefully so check schema and count aslo data ok 

# COMMAND ----------

products_df.display()
products_df.printSchema()
products_df.count()


# COMMAND ----------

# MAGIC %md
# MAGIC ## check all schema count data all is done so move data load into bronze folder with delta table format 

# COMMAND ----------


# here load the data into bronze layer with format deltha and name is file products 
products_df.write\
    .format("delta")\
    .mode("overwrite") \
    .save("/Volumes/workspace/default/data/E-commerce/Bronze/products")
