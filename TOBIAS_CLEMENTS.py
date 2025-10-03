# Time Complexity
# Best-case: O(nlogn)
# Average-case: 0(nlogn)
# Worst-case: 0(n^2)
#[11, 12, 1, 9, 6, 5, 4, 7]
def quick_sort(arr, start, end): #
    if start < end: #
        print(f"---- Quick sort from index:{start} to {end}----- \n Array segment before partitioning:", "".join(map(str, arr[start:end+1])), ", Pivot", arr[end])

        pivot_index = partition(arr, start, end)

        print(f",Pivot:{arr[pivot_index]}")

        print(f"Array segment after partitioning, {start} to {end}):","" .join(map(str, arr[start:end + 1])))

        quick_sort(arr, start, pivot_index -1)
        quick_sort(arr, pivot_index + 1, end)


def quick_sort(arr, start, end):
    if start < end:

        print(f"------ Quick sorting from index: {start} to {end} -----")

        print("Array segment before partitioning:", " ".join(map(str, arr[start:end + 1])), ", Pivot:", arr[end])

        pivot_index = partition(arr, start, end)

        print("Array segment after partitioning:", " ".join(map(str, arr[start:end + 1])))

        quick_sort(arr, start, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, end)


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


arr = [11, 12, 1, 9, 6, 5, 4, 7]
quick_sort(arr, 0, len(arr) - 1)
print(f"The final sorted array: {arr}")


# ______Quick sorting from index: start to end ______
# Array segement before partitioning: [arr start. arr start+1, ..., arr end]
# Array segement after partitioning: [arr start, arr start+1, ..., arr end]