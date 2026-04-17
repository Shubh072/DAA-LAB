def binary_search(arr, low, high, key):
    if low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] > key:
            return binary_search(arr, low, mid - 1, key)
        else:
            return binary_search(arr, mid + 1, high, key)
    else:
        return -1


# Taking input from user
n = int(input("Enter array size: "))
arr = []

print("Enter array elements:")
for i in range(n):
    arr.append(int(input()))

# Sorting array (required for binary search)
(arr.sort())
print(arr)

key = int(input("Enter element to search: "))

# Calling recursive binary search
result = binary_search(arr, 0, n - 1, key)

# Output
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")
