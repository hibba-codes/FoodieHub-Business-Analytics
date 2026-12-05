import mysql.connector
import pandas as pd
from config import DB_PASSWORD

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=DB_PASSWORD,
    database="FoodieHub"
)

print(mydb)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM Orders")

data = cursor.fetchall()
df = pd.DataFrame(data, columns=[
    "Order_ID",
    "Customer_ID",
    "Order_Date",
    "Total_Amount",
    "Partner_ID"
])

print(df.head())
df.info()
print(df.shape)

print(df.describe())

print(df.sort_values(by= "Total_Amount" ,ascending= False))
print("\n")
print(df[df["Total_Amount"] >= 1000])

print(df.groupby("Customer_ID")["Order_ID"].count())

print(df.groupby("Customer_ID")["Total_Amount"].sum())

print(df.isnull().sum().sum())

df.to_csv("Data/Orders.csv", index=False)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM Customers")

data = cursor.fetchall()
df_customer = pd.DataFrame(data, columns=[
    "Customer_ID",
    "Customer_Name",
    "City",
    "Phone_No"
])
print(df_customer)
df_customer.to_csv("Data/Customers.csv", index=False)


cursor = mydb.cursor()
cursor.execute("SELECT * FROM Restaurants")

data = cursor.fetchall()
df_restaurant = pd.DataFrame(data, columns=[
    "Restaurant_ID",
    "Restaurant_Name",
    "City"
])
print(df_restaurant)
df_restaurant.to_csv("Data/Restaurants.csv", index=False)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM Food_Items")

data = cursor.fetchall()
df_food_Items = pd.DataFrame(data, columns=[
    "Food_ID",
    "Food_Name",
    "Price",
    "Restaurant_ID"
])

print(df_food_Items)
df_food_Items.to_csv("Data/Food_Items.csv", index=False)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM Delivery_Partners")

data = cursor.fetchall()
df_delivery_Partners = pd.DataFrame(data, columns=[
    "Partner_ID",
    "Partner_Name",
    "City"
])

print(df_delivery_Partners)
df_delivery_Partners.to_csv("Data/Delivery_Partners.csv", index=False)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM Order_Details")

data = cursor.fetchall()
df_order_Details = pd.DataFrame(data , columns=[
    "Detail_ID",
    "Order_ID",
    "Food_ID",
    "Quantity"
])
print(df_order_Details)
df_order_Details.to_csv("Data/Order_Details.csv", index=False)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM Payments")

data = cursor.fetchall()
df_payments = pd.DataFrame(data , columns=[
    "Payment_ID",
    "Order_ID",
    "Payment_Method",
    "Payment_Status"
])

print(df_payments)
df_payments.to_csv("Data/Order_Payments.csv", index=False)