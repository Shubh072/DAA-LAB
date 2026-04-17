def partition(arr, l, r, pivot):

    while l <= r:

        while arr[l] < pivot:
            l += 1

        while arr[r] > pivot:
            r -= 1

        if l <= r:
            arr[l], arr[r] = arr[r], arr[l]
            l += 1
            r -= 1

    return l


def quick_sort(arr, l, r):

    if l < r:

        mid = (l + r) // 2
        pivot = arr[mid]

        index = partition(arr, l, r, pivot)

        quick_sort(arr, l, index - 1)
        quick_sort(arr, index, r)


n = int(input("Enter array size: "))

arr = []

print("Enter array elements:")
for l in range(n):
    arr.append(int(input()))

quick_sort(arr, 0, n - 1)

print("Sorted Array:")
print(arr)
