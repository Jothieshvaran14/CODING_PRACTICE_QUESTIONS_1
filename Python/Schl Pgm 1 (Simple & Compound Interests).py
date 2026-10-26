p=float(input("Enter the Principle Amt:"))
n=int(input("Enter the No.Of Years :"))
r=float(input("Enter the Rate Of Interest:"))

si=(p*n*r)/100

ci=p*(pow(1+r/100,n)-1)

print ("Simple interest:",si,"\nCompound Interest:",ci )
