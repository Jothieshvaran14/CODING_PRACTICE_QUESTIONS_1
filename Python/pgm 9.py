import pickle as p
f=open('abc.dat','wb+')
l2=[]
course=dict()
l1=[]
def ent(course):
    k=int(input('course ID'))
    v=input('course name')
    f1=input('facility')
    fe=int(input("fees"))
    course[k]=v,f1,fe
    p.dump(course,f)
def srh(course):
    a=input("enter the course")
    for i in course:
        if course[i][0]==a:
            print("Fees:",course[i][2])
def del1(course):
    def in1():
        x =int(input('course ID'))
        try:
            while True:
                I=p.load(f)
                if I[0]==x:
                    pass
                else:
                    l2.append(I)
                    print(l2)
        except EOFError:
            f.close()
    f=open('abc.dat','wb+')
    for i in l2:
        p.dump(i,f)
    in1()    
def dis(course):
    f.seek(0)
    print('course ID\tcourse name\tfacility\tfees')
    while True:
        try:
            l=p.load(f)
            for i in l:
                if i not in l1:
                    l1.append(i)
                    a=course[i]
                    print(i,'\t',a[0],'\t',a[1],'\t',a[2])
        except EOFError:
            break
while True:
    print('1.enter thedata\n2.search\n3.delete a record\n4.display the record\n5.exit')
    c=int(input('choice'))
    if c==1:ent(course)
    elif c==2:srh(course)
    elif c==3:del1(course)
    elif c==4:dis(course)
    elif c==5:break
    else:print('invalid bitch')
