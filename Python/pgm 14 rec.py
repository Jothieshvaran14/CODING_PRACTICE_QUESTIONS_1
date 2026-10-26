novow=[]
def pushnv(al):
    global novow
    vowel='aeiouAEIOU'
    s=0
    for i in al:
        s=1
        for j in i:
            if j in vowel:
                s=2
                break
        if s==1:
            novow.append(i)
All=[]
n=int(input('ento no. of words'))
for i in range (n):
    x=input('ento words')
    All.append(x)
pushnv(All)
while novow!=[]:
    print(novow.pop(),'is popped')
print('emp stack')
