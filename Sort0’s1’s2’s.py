def sort012(arr):
    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

    return arr

print("enter the elements of the array separated by spaces (only 0s, 1s, and 2s):")
input_array = list(map(int, input().strip().split()))
sorted_array = sort012(input_array)
print("Sorted array:", sorted_array)
