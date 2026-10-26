emp=[]
def Push():
    global emp
    a=input('Emp No:')
    b=input('Emp Name:')
    c=input('Emp Desig:')
    d=input('Emp sal:')
    x=(a,b,c,d)
    emp.append(x)
def Pop():
    global emp
    if emp!=[]:
        print('Del Rec:',emp.pop())
    else:
        print('Underflow')
def Peek():
    if emp!=[]:
        print('Last ele:',emp[-1])
    else:
        print('Stack is Empty')
def Disp():
    if emp!=[]:
        print(emp[-1],'<---TOP')
        for i in range(len(emp)-2,-1,-1):
            print(emp[i])
    else:
        print('Stack is Empty')
while True:
    print('\n1.Push\n2.Pop\n3.Peek\n4.Display\n5.Exit')
    ch=int(input('EYC(1-5)'))
    if ch==1:Push()
    elif ch==2:Pop()
    elif ch==3:Peek()
    elif ch==4:Disp()
    elif ch==5:break
    else:print('Incorrect Input')
