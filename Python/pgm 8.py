import pickle as p
f=open('abc.dat','wb+')
customer=dict()
l1=[]
def ent(customer):
    k=int(input('phone number'))
    v=input('name')
    customer[k]=v
    p.dump(customer,f)
def srh(customer):
    i=int(input('phone number'))
    if i in customer:
        print('name:',customer[i])
    else:
        print('not avai')
def mod(customer):
    i =int(input('phone number'))
    if i in customer:
        n=input('name')
        customer[i]=n
        p.dump(customer,f)
        print('successfully updated')
    else:
        print('phone number invalid')
def dis(customer):
    f.seek(0)
    print('name\tphone number')
    while True:
        try:
            l=p.load(f)
            for i in l:
                if i not in l1:
                    l1.append(i)
                    print(customer[i],'\t',i)
        except EOFError:
            break
print('1.enter thedata\n2.search\n3.modify\n4.display the record\n5.exit')
while True:
    c=int(input('choice'))
    if c==1:ent(customer)
    elif c==2:srh(customer)
    elif c==3:mod(customer)
    elif c==4:dis(customer)
    elif c==5:break
    else:print('invalid bitch!!!')
