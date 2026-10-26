a=0
def n(i):
    global a
    a=a+1
    print (a)
    if a<5:
        n()
    else:
        return a
def disp (i):
    if i == 6:
        return
    else:
        print(i)
        disp(i+1)
disp(1)
