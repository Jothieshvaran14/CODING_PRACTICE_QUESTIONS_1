import time
import matplotlib.pyplot as plt

def heapify(a, n, i):
    largest = i
    l=2*i+1
    r=2*i+2
    
    if l<n and a[l]>a[largest]:
        largest = l
        
    if r<n and a[r]>a[largest]:
        largest = r
        
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)

def heap_sort(a):
    n = len(a)
    for i in range(n//2-1,-1,-1):
        heapify(a, n, i)
    for i in range(n-1,0,-1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)

# Input from user
a = list(map(int, input("Enter the elements: ").split()))

# Plot original array
plt.figure()
plt.bar(range(len(a)), a, color='orange')
plt.title("Original Array - Bar Graph")
plt.xlabel("Index")
plt.ylabel("Value")
plt.show()

# Sorting and timing
t0 = time.time()
heap_sort(a)
t1 = time.time()

# Plot sorted array
plt.figure()
plt.bar(range(len(a)), a, color='green')
plt.title("Sorted Array - Bar Graph")
plt.xlabel("Index")
plt.ylabel("Value")
plt.show()

# Output
print("Sorted array:", a)
print(f"Time taken: {t1 - t0:.6f} seconds")

