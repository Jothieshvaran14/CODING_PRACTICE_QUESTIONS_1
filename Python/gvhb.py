s1=[]

def displayStack():
    print(s1)
def Push():
    a=int(input('enter;'))
    s1.append(a)
    displayStack()

def Pop():
    if s1==[]:
        print('underflow')
        displayStack()
        
    else:
        print('deleted',s1.pop())
        s1.pop(-1)
        s1.pop(len(s1(-1)))
def display():
    if s1==[]:
        print('underflow')
    else:
        top=len(s1)
        print(s1[top],'top')
        for i in range (top,-1,-1,-1):
            print(s1[i])
while True:
    ch=int(input('1.push\n2.pop\n3.display'))

    if ch==1:
        Push()
    elif ch==2:
        Pop()
    elif ch==3:
        display()
    elif ch==4:
        break
    else:
        print('pls die')
