f=open('Tharun.txt','w')
x='THE poem of the poem .\nin the poem .called the "p"\n therefore .the poem\n in the poem i.s the poem\n writtern by the p.oem itself\n the poem is released\n in the world called poem'
f.writelines(x)
f.close()
def words():
    w=0
    f=open('Tharun.txt','r')
    x=f.read()
    l=x.split()
    for i in l:
        if i.lower()=='the':
            w+=1
        else:pass
    print('no.of "the"s in the txt',w)
def lines():
    f=open('Tharun.txt')
    n=f.readlines()
    x=len(n)
    print('total lines',x)
    f.close()
def sentences():
    f=open('Tharun.txt')
    c=f.read()
    print('Total sentences:',c.count('.'))
    f.close()
while True:
    print('1.no.of"the"word \n2.no.of lines\n3.no.of sentences\n4.exit')
    c=int(input('eyc'))
    if c==1:
        words()
    elif c==2:
        lines()
    elif c==3:
        sentences()
    elif c==4:
        break
    else:
        print('invaild')
    
    
