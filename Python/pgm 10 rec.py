import csv
def appendo():
    csvf = open('BankAccount1.csv', mode = 'a',newline='')
    mywr = csv.writer(csvf,delimiter=',')
    Accno = input("Enter Account Number: ")
    Name = input("Enter Account Holder Name: ")
    Address = input("Enter Account Holder Address: ")
    Mobileno = input("Enter Account Holder Mobileno: ")
    Balance = float(input("Enter Account Holder Balance: "))
    mywr.writerow([Accno, Name, Address, Mobileno, Balance])
    csvf.close()    
def Read():
    with open('BankAccount1.csv') as csvf:
        myrd = csv.reader(csvf,delimiter=',')
        nr= len(list(myrd))
        if (nr == 0):print("No records in the File")
        else:
            csvf.seek(0,0)
            myrd = csv.reader(csvf,delimiter=',')
            for r in myrd:
                print("Account: ",r)
def sercho(accn):
    found=False
    with open('BankAccount1.csv') as csvf:
        myrd = csv.reader(csvf,delimiter=',')
        for r in myrd:
            if(r[0] == accn):
                print(r)
                found=True
            elif found==False:print('no rec')
def updato(accn):
    found = False
    csvf = open('BankAccount1.csv','r+',newline='')
    temp=[]
    myrd = csv.reader(csvf,delimiter=',')
    for r in myrd:
        if(r[0]== accn):
            print('\n1.name\n2.address\n3.mobileno\n4.balance')
            cd=int(input('eyc'))
            if cd==1:
                nm=input('enter name')
                r[1]=nm
            elif cd==2:
                ad=input('enter address')
                r[2]=ad
            elif cd==3:
                mb=input('enter moblieno')
                r[3]=mb
            elif cd==4:
                bal=input('enter balance')
                r[4]=bal
            found=True
            temp.append(r)
    mywr=csv.writer(csvf,delimiter=',')
    csvf.seek(0,0)
    mywr.writerows(temp)
    csvf.close()
    if found==False:
        print('err')
    else:
        print('updated')
def deleto(accn):
    found=False
    csvf=open('BankAccount1.csv','r')
    temp=[]
    myrd=csv.reader(csvf,delimiter=',')
    for i in myrd:
        if i[0]==accn:
            found=True
        else:
            temp.append(i)
    csvf.close()
    csvf1=open('BankAccount1.csv','w',newline='')
    mywr=csv.writer(csvf1,delimiter=',')
    mywr.writerows(temp)
    csvf1.close()
    if found==False:
        print('err')
    else:
        print('deleted')
print('\n1.appendo\n2.reado\n3.searcho\n4.updato\n5.deleto')
ch=0
while ch!=6:
    ch=int(input('enter ur choice'))
    if ch==1:appendo()
    elif ch==2:Read()
    elif ch==3:
        ac=input('enrtererere acc no')
        sercho(ac)
    elif ch==4:
        ac=input('enter ac no')
        updato(ac)
    elif ch==5:
        ac=input('enter ac no to del.')
        deleto(ac)
    elif ch==6:
        print('pls die')
    else:
        print('u HAVE TO DIE!')
        
