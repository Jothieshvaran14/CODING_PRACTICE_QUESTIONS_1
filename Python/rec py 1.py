import mysql.connector as m
a=m.connect(host='localhost',user='root',passwd='raja')
if a.is_connected():
    print('Connected Successfully')
b=a.cursor()
#b.execute('CREATE DATABASE COMPANY;')
b.execute('USE COMPANY;')
#b.execute('CREATE TABLE STATIONARY(SID CHAR(5), STATIONARY_NAME VARCHAR(20),COMPANY CHAR(4),PRICE INT);')
# Create a table called ‘stationary’ with above given details.
print('Enter the details for stationary Table:')
for i in range(5):
    s = input('Enter S_ID value:')
    sn = input('Enter STATIONARY_NAME:')
    cn = input('Enter COMPANY NAME:')
    price = int(input('Enter Price Value:'))
    b.execute('INSERT INTO STATIONARY VALUES("{}","{}","{}",{})'.format(s,sn,cn,price))
 # Write the insert query to insert 5 tuples into the table ‘stationary’.
query='SELECT * FROM STATIONARY WHERE PRICE <10;'
# Write the query to select all the records whose price is below 10.
b.execute(query)
c = b.fetchall()
for i in c:
    print(i)
query='SELECT * FROM STATIONARY;'
# Write a statement to retrieve all the records from the table.
b.execute(query)
c = b.fetchall()
for i in c:
    print(i)
a.commit()
a.close()
