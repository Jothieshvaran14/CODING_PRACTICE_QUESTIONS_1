import time
import matplotlib.pyplot as plt

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

arr = list(map(int, input("Enter elements separated by space: ").split()))
plt.bar(range(len(arr)), arr, color='r');
plt.title("Original Array");
plt.show()

start = time.time()
arr = quick_sort(arr)
end = time.time()

plt.bar(range(len(arr)), arr, color='g'); plt.title("Sorted Array"); plt.show()
print(f"Sorted array: {arr}")
print(f"Time taken: {end - start:.6f} seconds")

