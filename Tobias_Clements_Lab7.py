# Lab 7 Merge sort function
# Write a recursive Python function called merge_sort(…)
# that takes an unsorted list of integers as input and returns a sorted
# list in descending order using the merge sort algorithm.
# Example list in descending order
# Please include at least 8-10 brief comments within your code to demonstrate
# your understanding of how the merge sort algorithm works.

# This function will merge the divide the list
def merge_sort(arr):
# if the length of the arr is less than 1 return the arr/list of values after the function runs
    if len(arr) <= 1:
# return the the arr
        return arr
# Defines the left side of the list by assigning left_side to the range left of mid
    left_side = arr[:len(arr)//2]
# Defines the left side of the list by assigning right_side to the range right of mid
    right_side = arr[len(arr)//2:]
# Uses the the function merge_sort( ) to sort the left half
    left_sorted = merge_sort(left_side)
# Uses the function t merge_sort() to sort the right half
    right_sorted = merge_sort(right_side)
# Sort arr is the merging of the two sorted lists
    sort_arr = sort_two_sides(left_sorted,right_sorted)
# returns the defined assorted array
    return sort_arr



# This function will sort the 2 lists
def sort_two_sides(left_side, right_side):
# sorted_numbers is a empty list
    sorted_numbers = []
# i index is set equal to 0
    i = 0
# j index is set equal to 0
    j = 0
# i and j will be used to represent values within the left and right sorted lists so if any possible value of i is less than
    while i < len(left_side) and j < len(right_side):
# if the value checking in the left list is less than or equal to the
        if left_side[i] < right_side[j]:
# take the sorted_numbers and put them at the end of the left
            sorted_numbers.append(left_side[i])
# i is now one up the index of the
            i += 1
# This ends the current iteration in a for or while loop
            continue
# sorted_numbers that are appended to the
        sorted_numbers.append(right_side[j])
#
        j += 1
#
    while i < len(left_side):
#
        sorted_numbers.append(left_side[i])
#
        i = i + 1
#
    while j < len(right_side):
#
        sorted_numbers.append(right_side[j])
#
        j = j + 1
#
    return sorted_numbers
#

arr = [1 ,5 ,30 ,6 ,7 ,2, 570, 28]

#
result = merge_sort(arr)
reversed_result = result[::-1]

print(reversed_result)


