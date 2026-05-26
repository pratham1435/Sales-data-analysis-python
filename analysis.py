#importing Libraries
import pandas as pd
import matplotlib.pyplot as plt

#reading csv file and filling null values
df = pd.read_csv('Superstore.csv', encoding='latin1')
df.fillna(0, inplace = True)

# changing datatypes
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Month'] = df['Order Date'].dt.month

total_sale = df['Sales'].sum()
total_profit = df['Profit'].sum()
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(5)
top_categories = df.groupby('Category')['Sales'].sum()
monthly_sales = df.groupby('Month')['Sales'].sum()

print("\nSales Summery")
print("="*45)
print("Total Sale :",total_sale,)
print("Total Profit :",total_profit,"\n")
print("="*45)
print("\n",top_products,"\n")
print("="*45)
print("\n",top_categories,"\n")
print("="*45)
print("\n",monthly_sales)

monthly_sales.plot(kind='bar',color = 'green')
plt.title("Monthly Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

top_products.plot(kind='bar',color = 'yellow')
plt.title("Top 5 Products")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

top_categories.plot(kind='bar',color = 'red')
plt.title("Top Categories")
plt.xlabel("Categories")
plt.ylabel("Sales")
plt.show()
