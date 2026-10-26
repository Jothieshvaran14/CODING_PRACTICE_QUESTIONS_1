import mysql.connector as mys
con = mys.connect(host="localhost",user="root",password='raja')
cur = con.cursor()
con.commit=True
try:
    cur.execute('create database db')
    cur.execute('use db')
    cur.execute('create table books(bid int,title varchar(255),author varchar(255),status varchar(255))')
    cur.execute('create table books_issued(bid int,issued_to varchar(255))')
    
    
except:
    cur.execute('use db')

    
    
    
