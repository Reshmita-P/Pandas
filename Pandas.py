import pandas as pd

# Read file
data = pd.read_csv("products.csv")
df = pd.DataFrame(data)
print(df)

#select id
print('ID',df['id'])
print('Max ID', df['id'].max())

# select the product, price, engine of max price
maxprice = df['price'].max()
result = df[df['price'] == maxprice]
print(result[['product','price','engine']])

#id > 50
idg = df[df['id']>50]
print(idg)

#above avg
a_avg = df[df['height_mm']>df['height_mm'].mean()]
print('average height',df['height_mm'].mean())
print(a_avg)

#min price from last 10 rows
print(df[['id','price']].tail(10).min())

# even price from 1st 5 rows
res = df.head(5)
print(res[res['price'] % 2==0])

# Index and Slicing

# Print all rows of the 1st column
print(df.iloc[0:,0])

# Print all columns of 2nd row
print(df.iloc[2,0:])

# Print last column
print(df.iloc[0:,-1])

# Print 1st 2 columns
print(df.iloc[0:,-2:])

# Print 1st 2 rows
print(df.iloc[:2,:]) 

# Print 1st 2 rows of 1st 3 columns
print(df.iloc[0:2,0:3])

# Last 5 rows, last 3 columns
print(df.iloc[-5:,-3:])

# 1st 10 rows, 1st 5 rows
print(df.iloc[0:10,0:5])

