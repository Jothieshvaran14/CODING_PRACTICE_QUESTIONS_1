ch=0

while(ch!=5):
    print("\n1.Pyramid \n2.Inverted Pyramid \n3.Hollow Pyramid \n4.Inverted Hollow Pyramid \n5.Exit")
    ch=int(input("Enter Your Choice"))

    if (ch==1):
        n=int(input("No Of Steps:"))
        for i in range(1,n+1):
            for k in range (i,n):
                print(end="")
            for j in range(2*i-1):
                print("*",end="")
            print()
    elif (ch==2):
        n=int(input("No Of Steps:"))
        for i in range(n,-1,-1):
            for k in range (i,n):
                print(end="")
            for j in range(2*i-1):
                print("*",end="")
            print()
    elif (ch==3):
        n=int(input("No Of Steps:"))
        for i in range(1,n+1):
            for k in range (i,n):
                print(end=" ")
            for j in range(2*i-1):
                if(j==0 or j==2*i-2 or i==n):
                    print("*",end="")
                else:
                    print(end=" ")
            print()
    elif (ch==4):
        n=int(input("No Of Steps:"))
        for i in range(n,-1,-1):
            for k in range (i,n):
                print(end=" ")
            for j in range(2*i-1):
                if(j==0 or j==2*i-2 or i==n):
                    print("*",end="")
                else:
                    print(end=" ")
            print()
    elif (ch==5):
        print("Exited")
    else:
        print("give a valid option")
        
