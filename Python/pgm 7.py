def Txtfle(a):
    x=a+'.txt'
    f=open(x,'w+')
    b=input('content')
    f.writelines(b)
    f.seek(0)
    v=0
    d=0
    c=0
    sp=0
    vow='aeiouAEIOU'
    con='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
    dig='0123456789'
    for i in b:
        if i in vow:
            v+=1
        elif i in con:
            c+=1
        elif i in dig:
            d+=1
        else:
            sp+=1
    while True:
        ch=int(input('1.no.of vowels\n2.no.of consonents\n3.no.of digits\n4.no.of spl chr\n5.EXIT!\n EYC:'))
        if ch==1:
            print(v)
        elif ch==2:
            print(c)
        elif ch==3:
            print(d)
        elif ch==4:
            print(sp)
        elif ch==5:
            break
        else:print('invalid')
        f.close()
z=input('enter file name')
Txtfle(z)


print('==================================================================HENCE THE PROGRAM HAS BEEN EXECUTED SUCCESSFULLY!!!===============================================================')
