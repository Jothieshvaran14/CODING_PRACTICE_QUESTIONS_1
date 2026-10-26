ch=0
while(ch!=6):
    print("\n1.Horizontal \n2.Vertical \n3.Continous \n4.Alpha(Left Align) \n5.Aplha(Right Align) \n6.Exit")
    ch=int(input("Enter Ur Choice: "))
    if(ch==1):
        n=int(input("Enter the no of Steps: "))
        for i in range(1,n+1):
            for j in range(1,i+1):
                print(i, end=" ")
            print()
    elif(ch==2):
        n=int(input("Enter the no of Steps: "))
        for i in range(1,n+1):
            for j in range(1,i+1):
                print(j,end=" ")
            print()
    elif(ch==3):
        k=1
        n=int(input("Enter the no of Steps: "))
        for i in range(1,n+1):
            for j in range(1,i+1):
                print(k, end=" ")
                k=k+1
            print()
    elif(ch==4):
        n=int(input("Enter the no of Steps(Left Align): "))
        for i in range(n):
            c=65
            for j in range(i+1):
                print(chr(c),end="")
                c=c+1
            print()
    elif(ch==5):
        n=int(input("Enter the no of Steps(Right Align): "))
        for i in range(n):
            c=65
            for k in range(i,n-1):
                print(end=" ")
            for j in range(i+1):
                print(chr(c),end="")
                c=c+1
            print()
    elif(ch==6):
        print("Thank You !!!")
    else:
        print("Enter the valid choice between 1 and 6")
