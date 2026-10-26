import mysql.connector as m
a=m.connect(host='localhost',user='root',passwd='raja')
if a.is_connected():
    print('connected')
    z=a.cursor()
    z.execute('use rev1;')
    z.execute('create table lol({} int,{} int,{} int);'.format('asd','sdf','dfg'))
else:
    print('error')
