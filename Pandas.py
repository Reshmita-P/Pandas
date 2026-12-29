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
