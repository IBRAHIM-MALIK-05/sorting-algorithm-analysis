import time

# Selection Sort 
def selection_sort(my_list):
    n = len(my_list)
    for i in range(n):
        # find the smallest number in the rest of the list
        min_pos = i
        for j in range(i + 1, n):
            if my_list[j] < my_list[min_pos]:
                min_pos = j
        # swap the numbers using a temp variable
        temp = my_list[i]
        my_list[i] = my_list[min_pos]
        my_list[min_pos] = temp
    return my_list

#  Bubble Sort 
def bubble_sort(my_list):
    n = len(my_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if my_list[j] > my_list[j + 1]:
                # simple swap
                temp = my_list[j]
                my_list[j] = my_list[j + 1]
                my_list[j + 1] = temp
    return my_list

#  Quick Sort 
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0] 
        less = []
        greater = []
        for i in range(1, len(arr)):
            if arr[i] <= pivot:
                less.append(arr[i])
            else:
                greater.append(arr[i])
        return quick_sort(less) + [pivot] + quick_sort(greater)

#  Merge Sort 
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = 0
        j = 0
        k = 0
        
      
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1
    return arr

# Testing part
def run_test(name, sort_func, data):
    t_total = 0
    for i in range(3):
        copy_data = list(data) # make a copy so we don't sort the original
        t1 = time.time()
        sort_func(copy_data)
        t2 = time.time()
        t_total += (t2 - t1)
    
    avg = t_total / 3
    print(name, "Time:", avg)


s5_sorted = [1, 2, 3, 4, 5]
s5_reverse = [5, 4, 3, 2, 1]
s100_sorted = list(range(1, 101))
s100_reverse = list(range(100, 0, -1))

data_list = [s5_sorted, s5_reverse, s100_sorted, s100_reverse]
names = ["Size 5 Sorted", "Size 5 Reverse", "Size 100 Sorted", "Size 100 Reverse"]

# Run everything
print("--- selection sort ---")
for i in range(4):
    run_test(names[i], selection_sort, data_list[i])

print("\n--- bubble sort ---")
for i in range(4):
    run_test(names[i], bubble_sort, data_list[i])

print("\n--- quick sort ---")
for i in range(4):
    run_test(names[i], quick_sort, data_list[i])

print("\n--- merge sort ---")
for i in range(4):
    run_test(names[i], merge_sort, data_list[i])