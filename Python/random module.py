import random

upper = [chr(x) for x in range(65, 91)] 
lower = [chr(x) for x in range(97, 122)]

uc = random.randint(0,25)
lc = random.randint(0,25)

print(upper[uc])
print(lower[lc])
