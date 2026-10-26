def textfile(a):
    f=open(a,'w+')
    ch='y'
    while ch=='y':
        x=input('enter a str')
        f.write(x)
        f.write('\n')
        ch=input('y/n')
    if ch=='n': 
        f.seek(0)
        st=f.read()
        v,c,d,s=0,0,0,0
        for i in range(len(st)):
            ch=st[i]
            if (ch.isalpha()):
                ch=ch.lower()
                if ch in 'aeiou':
                    v+=1
                else:
                    c+=1
            elif (ch.isdigit()):
                d+=1
            else:
                s+=1
    print('vowels',v,'\ncons',c,'\ndigi',d,'\nspl',s)
    f.close()
    
x='text1.txt'
textfile(x)
