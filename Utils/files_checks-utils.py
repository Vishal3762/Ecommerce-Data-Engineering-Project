# Databricks notebook source
# MAGIC %md
# MAGIC ## here check all path and file exits in this folder using dbutils method

# COMMAND ----------

# using this command i will check all file is available in the folder 
display(dbutils.fs.ls("/Volumes/workspace/default/data/E-commerce/Row_data/"))

# COMMAND ----------

# check the row-data go to write folder or bronze layer 

display(dbutils.fs.ls("/Volumes/workspace/default/data/E-commerce/Bronze/customers/"))