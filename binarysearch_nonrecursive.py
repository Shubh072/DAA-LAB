# Iterative Binary Search
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Taking input from user
n = int(input("Enter array size: "))
arr = []

print("Enter array elements:")
for i in range(n):
    arr.append(int(input()))

# Sorting array (Binary Search requires sorted array)
# sorted(arr) → creates a new sorted list
# arr.sort() → modifies the original list
arr.sort()
print(arr)
key = int(input("Enter element to search: "))

# Function call
result = binary_search(arr, key)

# Output
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")
