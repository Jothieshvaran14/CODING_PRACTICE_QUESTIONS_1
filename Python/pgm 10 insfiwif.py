import csv,os
f=open('abs.csv','a+',newline='\n')
f.seek(0)
def append():
    fw=csv.writer(f)
    a=int(input('Acc No.'))
    b=input('Name')
    c=input('Address')
    d=int(input('Ph NO.'))
    x=[a,b,c,d]
    fw.writerow(x)
    f.seek(0)
def reado():
    fr=csv.reader(f)
    for i in fr:
        print(i)
def updt():
    global f
    a=int(input('enter acc no.'))
    fr=csv.reader(f)
    k=open('temp.csv','w',newline='\n')
    kw=csv.writer(k)
    s=0
    for i in fr:
        if i[0]!=a:
            kw.writerow(i)
        else:
            b=input('enter name:')
            c=input('Address')
            d=int(input('Ph NO.'))
            x=[a,b,c,d]
            kw.writerow(x)
            s+=1
    if s==0:
        return'invalid'
    else:
        f.close()
        k.close()
        os.remove('abs.csv')
        os.rename('temp.csv','abs.csv')
        f=open('abs.csv','a+',newline='\n')
        f.seek(0)
        return'modified'
def dele():
    global f
    a=int(input('enter acc no.'))
    fr=csv.reader(f)
    k=open('temp.csv','w',newline='\n')
    kw=csv.writer(k)
    s=0
    for i in fr:
        if i[0]!=a:
            kw.writerow(i)
            s+=1
        else:
            pass
    if s==0:
        return'invalid'
    else:
        f.close()
        k.close()
        os.remove('abs.csv')
        os.rename('temp.csv','abs.csv')
        f=open('abs.csv','a+',newline='\n')
        f.seek(0)
        return'deleted'
while True:
    ch=int(input('1.append\n2.read\n3.update\n4.delete\neyc'))
    if ch==1:
        append()
    elif ch==2:
        reado()
    elif ch==3:
        updt()
    elif ch==4:
        dele()
    elif ch==5:
        break
    else:
        print('invalid')
