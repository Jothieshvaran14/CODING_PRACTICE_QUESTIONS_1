import csv
def appendo():
    c1=open('cd.csv','a',newline='')
    mywr=csv.writer(c1,delimiter=',')
    cid=input('enter cid')
    cnm=input('enter cname:')
    fac=input('enter fac')
    fee=input('enter fee')
    mywr.writerow([cid,cnm,fac,fee])
    c1.close()
def reado():
    with open('cd.csv') as lol:
        mrd=csv.reader(lol,delimiter=',')
        nr=len(list(mrd))
        if nr==0:
            print('no rec')
        else:
            lol.seek(0,0)
            for i in mrd:
                print('course details:::::',i)
def searcho(coid):
    with open('cd.csv') as lol:
        mrd=csv.reader(lol,delimiter=',')
        for i in mrd:
            if i[0]==coid:
                print(i)
            else:
                print('not found')
def updato(coid):
    c1=open('cd.csv','r+',newline='')
    temp=[]
    mrd=csv.reader(c1,delimiter=',')
    for i in mrd:
        if i[0]==coid:
            print('\n1.name\n2.faculty\n3.fees')
            ci=int(input('eyc'))
            if ci==1:
                nm=input('enter name')
                i[1]=nm
            elif ci==2:
                fc=input('enter faculty')
                i[2]=fc
            elif ci==3:
                fe=input('enter fee')
                i[3]=fe
            temp.append(i)
            mwr=csv.writer(c1,delimiter=',')
            c1.seek(0,0)
            mwr.writerow(temp)
            c1.close()
            print('updated')
        else:
            print('err')
def deleto(coid):
    c1=open('cd.csv','r+',newline='')
    temp=[]
    mrd=csv.reader(c1,delimiter=',')
    for i in mrd:
        if i[0]==coid:
            pass
        else:
            temp.append(i)
    c1.close()
    c1=open('cd.csv','w',newline='')
    c1.seek(0,0)
    mwr=csv.writer(c1,delimiter=',')
    mwr.writerow(temp)
    c1.close()
ch=0
print("\n1.Append \n2.Read \n3.Search\n4.Update \n5.Delete \n6.Exit")
while ch!=6:
    ch=int(input("Enter Ur Choice: "))
    if(ch==1):
        appendo()
    elif(ch==2):
        reado()
    elif(ch==3):
        crid=input("Enter Course ID to be Searched: ")
        searcho(crid)
    elif(ch==4):
        cid=input("Enter Course ID to be Updated: ")
        updato(cid)
    elif(ch==5):
        crd=input("Enter Course ID to be Deleted: ")
        deleto(crd)
    elif(ch==6):
        print('pls dieee')
    else:
        print('u HAVE TO DIEEEE!')
