def add(i):
    if (i * 3)%2 == 0:
        i*=i
    else:
        i*=4
        return i
a=add(10)
print(a)
