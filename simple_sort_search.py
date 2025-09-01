
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                # Swap if elements are in wrong order
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Example usage:
numbers = [5, 3, 8, 6, 2]
print("Original list:", numbers)

sorted_numbers = bubble_sort(numbers)
print("Sorted list:", sorted_numbers)

search_for = 6
result = binary_search(sorted_numbers, search_for)

if result != -1:
    print(f"Found {search_for} at index {result}")
else:
    print(f"{search_for} not found in the list")