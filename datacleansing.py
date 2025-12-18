import pandas as  pd
import os

report_path = os.path.join(os.getcwd(),"reports")

#read the csv file
df_sales = pd.read_csv("daily_sales_data.csv")

# change the datatype of purchase date from object to datetime
df_sales["purchase_date"] = pd.to_datetime(df_sales["purchase_date"])

# get the month
df_sales["month_of_purchase"] = df_sales["purchase_date"].dt.month

# get city name from address
df_sales["city"] = df_sales["store_full_address"].str.split(",").str[1].str.strip()

df_monthly_total_sale = df_sales.groupby(["month_of_purchase", "city"]).agg(total_sales=("amount", "sum"))

df_monthly_total_sale["total_sales"] = df_monthly_total_sale["total_sales"].round(2)

df_monthly_total_sale.to_csv(os.path.join(report_path, "Monthly_Total_Sale.csv"))

df_monthly_total_sale.sort_values("month_of_purchase", ascending=False)

print(df_monthly_total_sale)