novowel=[]
vowol=[]
All=[]    
def Pushnv(N):
    global novowel
    global vowol
    vowel='aeiouAEIOU'
    for i in N:
        for j in range(len(i)):
            if i[j] in vowel:
                vowol.append(i)
                break
            else:
                novowel.append(i)
                break
def Pop():
    global novowel
    if novowel==[]:
        print('Empty Stack')
    else:
        print('deleted element',novowel.pop())
while True:
    ch=int(input('1.Push\n2.Pop\n3.Exit'))
    if ch==1:
        n=int(input('enter no of words'))

        for i in range(0,n):
            x=input('words')
            All.append(x)

        Pushnv(All)
    elif ch==2:Pop()
    elif ch==3:break
