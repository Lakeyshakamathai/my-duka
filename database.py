import psycopg2

conn = psycopg2.connect(host='localhost',port=5432,user='postgres',password='kamathai',dbname='myduka')
cur =conn.cursor()
cur.execute("select * from products")
products = cur.fetchall()
print(products)


conn = psycopg2.connect(host='localhost',port=5432,user='postgres',password='kamathai',dbname='myduka')
cur =conn.cursor()
cur.execute("select * from sales")
sales = cur.fetchall()
print(sales)



conn = psycopg2.connect(host='localhost',port=5432,user='postgres',password='kamathai',dbname='myduka')
cur =conn.cursor()
cur.execute("select * from stock")
stock = cur.fetchall()
print(stock)

cur.execute("insert into products(name,buying_price,selling_price)values('Headphones',1500,2500)")
conn.commit()
print(products)



cur.execute("insert into stock(pid,stock_quantity)values(3,100)")
conn.commit()
print(stock)


cur.execute("insert into sales(pid,quantity)values(3,1)")
conn.commit()
print(sales)
 

 