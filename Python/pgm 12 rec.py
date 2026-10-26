def IsEmpty(st):
    if st==[]:
        return True
    else:
        return False
def PUSH(st,it):
    st.append(it)
def POP(st):
    if IsEmpty(st):
        print( 'Underflow')
    else:
        print('popped',st.pop())
def PEEK(st):
    if IsEmpty(st):
        print( 'Undieflow')
    else:
        TOP=len(st)-1
        print('TOP','-->',st[TOP])
def DISPLAY(st):
    if IsEmpty(st):
        print('Empty Stack')
    else:
        TOP=len(st)-1
        print('TOP-->',st[TOP])
        for i in range(TOP-1,-1,-1):
            print(st[i])
staack=[]
ch=0
print("\n1.Push \n2.Pop \n3.Peek\n4.Display \n5.Exit")
while ch!=6:
    ch=int(input('eyc'))
    if ch==1:
        Empno = input("Enter Employee Number: ")

        Empname = input("Enter Employee Name: ")

        Desig = input("Enter Employee Desig: ")
        Salary = float(input("Enter Employee Salary: "))

        emp =(Empno,Empname,Desig,Salary)

        PUSH(staack,emp) 

    elif ch==2:
        POP(staack)
    elif ch==3:
        PEEK(staack)
    elif ch==4:
        DISPLAY(staack)
    elif ch==5:
        print('pls die')
        break
