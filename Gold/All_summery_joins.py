# Databricks notebook source
# MAGIC %md
# MAGIC ## here i am perforn the all table join and aslo combine the result and show all data 
# MAGIC

# COMMAND ----------

# here i am read the silver layer data and combine using joins 

customer_df = spark.read\
              .format("delta")\
              .load("/Volumes/workspace/default/data/E-commerce/Silver/customers/") 

order_df = spark. read\
           .format("delta")\
           .load("/Volumes/workspace/default/data/E-commerce/Silver/orders/")
# this is csv file no delta thats why here all parameter is must otherwise they give the error 
payment_df = spark.read\
             .format("csv")\
             .option("header", "true") \
             .option("inferSchema", "true") \
             .load("/Volumes/workspace/default/data/E-commerce/Row_data/olist_order_payments_dataset.csv")
payment_df.display()

# COMMAND ----------

# MAGIC %md
# MAGIC ## first 3 data frame read now created new one add thats add 2 df join data  then same df add 3 df data means new_df = 1st + 2nd join then new_df+ 3rd join 

# COMMAND ----------

# here perform the join operation first new created df thats assign 1+2 join data 


customer_order_df = order_df.join(customer_df,on= "customer_id",how="left")

customer_order_df.display()

# COMMAND ----------

# first two data frame add now add 3 to this data frame 

all_customer_order_payment_df = customer_order_df.join(payment_df,on="order_id",how="left")

# show 3 df data 
all_customer_order_payment_df.display()
all_customer_order_payment_df.count()

# COMMAND ----------

# MAGIC %md
# MAGIC ##After all 3 data join into one df now this df save or write  into delta format on gold 

# COMMAND ----------

all_customer_order_payment_df.write\
                              .mode("overwrite")\
                              .format("delta")\
                              .save("/Volumes/workspace/default/data/E-commerce/Gold/all_combine_data")