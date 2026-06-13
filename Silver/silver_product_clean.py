# Databricks notebook source
# MAGIC %md
# MAGIC ## here load the data into bronze and clean remove null and agian load to gold 
# MAGIC

# COMMAND ----------

product_bronze_df = spark.read\
                    .format("delta")\
                    .load("/Volumes/workspace/default/data/E-commerce/Bronze/products/")
product_bronze_df.printSchema()


# COMMAND ----------

# check the data and count aslo with null and duplicates 

product_bronze_df.display()
product_bronze_df.count()
product_bronze_df.dropDuplicates().count()

# COMMAND ----------



from pyspark.sql.functions import col, count, when

product_bronze_df.select([
    count(when(col(c).isNull(),c)).alias(c)
    for c in product_bronze_df.columns
    
    ]).show()

# COMMAND ----------

# clean or fill the value in missing row give default value not drop 

product_clean_df = product_bronze_df.fillna(
    {"product_category_name":"Unknown"}
)
product_clean_df.display()

# COMMAND ----------

product_clean_df = product_clean_df.fillna(
    {"product_name_lenght":0,
    "product_description_lenght":0,
    "product_photos_qty":0}

)
product_clean_df.display()

# COMMAND ----------

from pyspark.sql.functions import when 

product_clean_df = product_clean_df.withColumn(
                        "product_category_info",
                        when(col("product_category_name") == "Unknown",1
                             ).otherwise(0)
                                               
                    )
    

# COMMAND ----------

# All the requirment fullfill so data load to gold layer for furture trasnformation 

product_clean_df.write\
                .format("delta")\
                .mode("overwrite")\
                .save("/Volumes/workspace/default/data/E-commerce/Silver/products")