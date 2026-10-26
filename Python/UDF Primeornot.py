def isprime(num):
    for n in range(2,int(num**0.5)+1):
        if num%n==0:
            print("false")
        else:
            print("true")
            break
a=int(input("s"))
isprime(a) 
