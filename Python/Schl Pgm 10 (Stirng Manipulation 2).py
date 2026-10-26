str1=input("Enter a Line:")
w=1
v=0
d=0
u=0
s=0
vowel="aeiouAEIOU"
for i in range (len(str1)):
    if (str1[i]>='0'and str1[i]<='9'):
            d+=1
    elif ((str1[i]>='a' and str1[i]<='z')or(str1[i]>='A'and str1[i]<='Z')):
        if(str1[i]>='A'and str1[i]<='Z'):
            u+=1
        if str1[i]in vowel:
            v+=1
    elif(str1[i]==' '):
            w+=1
    else:
            s+=1
print("No Of Words:",w)
print("No Of Vowels",v)
print("No Of Upper Case",u)
print("No Of Digits",d)
print("No Of Spl Chr",s)
