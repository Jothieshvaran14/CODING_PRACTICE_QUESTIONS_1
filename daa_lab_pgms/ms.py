import time
import matplotlib.pyplot as plt


def merge_sort(arr):
    if len(arr) <= 1: 
        return arr
    mid = len(arr) // 2
    l = merge_sort(arr[:mid])
    r = merge_sort(arr[mid:])
    res = []
    while l and r:
        res.append((l if l[0] < r[0] else r).pop(0))
    return res + l + r

def runtime_input():

    arr = list(map(int, input("Enter elements separated by space: ").split()))
    
    plt.bar(range(len(arr)), arr, color='red')
    plt.title("Original Array")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.show()

    start = time.time()
    sorted_arr = merge_sort(arr)
    end = time.time()

    plt.bar(range(len(sorted_arr)), sorted_arr, color='green')
    plt.title("Sorted Array")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.show()

    print(f"\nSorted array: {sorted_arr}")
    print(f"Time taken to sort: {end - start:.69f} seconds")

runtime_input()

