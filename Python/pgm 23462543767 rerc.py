import csv
def appendo():
    global csv
    f=open('ba.csv','a',newline='')
    w=csv.writer(f,delimiter=',')
    a=input('Enter acsv no.')
    b=input('name')
    csv=input('address')
    d=input('mob no.')
    e=input('balancsve')
    w.writerow([a,b,csv,d,e])
    f.close()
def reado():
    f=open('ba.csv','r')
    r=csv.reader(f,delimiter=',')
    nr=len(list(r))
    if nr==0:
        print('no recsv')
    else:
        f.seek(0,0)
        r=csv.reader(f,delimiter=',')
        for i in f:
            print(i)
def searcsvh():
    with open('ba.csv') as f:
        v=False
        r=csv.reader(f,delimiter=',')
        acc=input('ente acc no.')
        for i in r:
            if i[0]==acc:
                print(i)
                v=True
    if v==False:
        print('no fing recsv')
def updato():
    f=open('ba.csv','r+',newline='')
    temp=[]
    acsvcsv=input('acsvcsv no.')
    v=False
    r=csv.reader(f,delimiter=',')
    for i in r:
        if i[0]==acsvcsv:
            print("\n1.Name \n2.Address \n3.Mobileno\n4.Balancsve")
            csvh=int(input("Enter Ur chioce: "))

            if csvh==1:
                q=input('name;')
                i[1]=q
            elif csvh==2:
                q=input('address')
                i[2]=q
            elif csvh==3:
                q=input('mobile no.')
                i[3]=q
            elif csvh==4:
                q=input('bal')
                i[4]=q
            v=True
            temp.append(i)
    w=csv.writer(f,delimiter=',')
    f.seek(0,0)
    w.writerows(temp)
    f.close()
    if v==False:
        print('no recsv')
    else:
        print('yes recsv')

def deleto():
    f=open('ba.csv','r',newline='')
    temp=[]
    an=input('acc name.')
    v=False
    r=csv.reader(f,delimiter=',')
    for i in r:
        if i[0]!=an:
            temp.append(r)
        else:
            v=True
    f.close()
    f=open('ba.csv','r',newline='')
    w=csv.writer(f,delimiter=',')
    w.writerows(temp)
    f.close()
    if v==False:
        print('no recsv')
    else:
        print('yes recsv')

while True:
    csvh=int(input("\n1.Append \n2.Read \n3.Searcsvh\n4.Update\n5.Delete\n6.Exit"))
    if(csvh==1):
        appendo()
    elif csvh==2:
        reado()
    elif csvh==3:
        searcsvh()
    elif csvh==4:
        updato()
    elif csvh==5:
        deleto()
    else:
        print('ty')
        










        




            
