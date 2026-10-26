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
    else:
        print("**")
        
