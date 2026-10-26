import csv,os
def enterdata():
    f=open('abc.csv','w',newline='')
    while True:
        a=csv.writer(f)
        an=int(input('acc no'))
        n=input('name')
        ad=input('address')
        m=int(input('ph no'))
        b=float(input('balance'))
        l=[an,n,ad,m,b]
        a.writerow(l)
        ch=input('do u want to cont Y/N')
        if ch=='N' or ch=='n':
            break
    f.close()    
def search():
    c=0
    f=open('abc.csv','r')
    a=input('acc no')
    b=csv.reader(f) 
    for i in b:
        if (a == i[0]):
            print(i[0],i[1],i[2],i[3],i[4])
            c=1
    if c==0:
        print('acc no inavai')
    f.close()
def update():
    f=open('abc.csv','r')
    f1=open('temp.csv','w',newline='')
    a=csv.reader(f)
    x=csv.writer(f1)
    b=input('acc no to update')
    c=input('record needed to be updated\nn for Name\na for address\nm for mobile\nb for balance')
    if c=='n' :
        for i in a:
            if b==i[0]:
                d=input('name')
                i[1]=d
                x.writerow(i)
            else:
                x.writerow(i)
    if c=='a' :
        for i in a:
            if b==i[0]:
                d=input('add')
                i[2]=d
                x.writerow(i)
            else:
                x.writerow(i)
    if c=='m' :
        for i in a:
            if b==i[0]:
                d=int(input('ph no'))
                i[3]=d
                x.writerow(i)
            else:
                x.writerow(i)
    if c=='b' :
        for i in a:
            if b==i[0]:
                d=int(input('bala'))
                i[4]=d
                x.writerow(i)
            else:
                x.writerow(i)
    print("successfully updated")
    f.close()
    f1.close()
    os.remove('abc.csv')
    os.rename('temp.csv','abc.csv')
def delete():
    f=open('abc.csv','r')
    f1=open('temp.csv','w',newline='')
    a=csv.reader(f)
    x=csv.writer(f1)
    b=input('acc no to delete')
    for i in a:
        if b!=i[0]:
            x.writerow(i)
            print('successfully deleted')
    f.close()
    f1.close()
    os.remove('abc.csv')
    os.rename('temp.csv','abc.csv')
def dis():
    f=open('abc.csv','r')
    a=csv.reader(f)
    for i in a:
        print(i)
while True:
    ch=int(input('1.ent data\n2.srh\n3.update\n4.delete\n5.dis\n6.exit'))
    if ch==1:enterdata()
    if ch==2:search()
    if ch==3:update()
    if ch==4:delete()
    if ch==5:dis()
    if ch==6:break
