# Linear Search Algorithm
'''
items=[10,20,30,40,50]
key=40
c=0
for i in items:
    if i==key:
        c=1
if c==1:
    print("Element found")
else:
    print("Element not found")
'''


'''
items = {1:10, 2:20, 3:30, 4:40, 5:50}
key = 40
c = 0
for value in items.values():
    if value == key:
        c = 1

if c == 1:
    print("Element found")
else:
    print("Element not found")
'''

# Binary Search
'''
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
a = [2, 4, 6, 8, 10, 12, 14]
a.sort()
print(a)
a.reverse()
print(a)
result=binary_search(a,3)
print(result)
'''

# Bubble Sort
'''
def bubblesort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if(arr[j]>arr[j+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
            print(arr)
        print()
    print(arr)
a=[9,4,3,2,8,10,6]
bubblesort(a)
'''


'''
students = {}
l = int(input("Enter the number of students: "))
for i in range(l):
    name = input("Enter the name of students: ")
    marks = int(input("Enter the marks of students: "))
    students[name] = marks
items = list(students.items())
print(items)
for i in range(l):
    for j in range(0, l - i - 1):
        if items[j][1] > items[j + 1][1]:
            items[j], items[j + 1] = items[j + 1], items[j]
print("The students in ascending order of marks are:")
for i in range(l):
    print(items[i][0], ":", items[i][1])
'''


'''
num = []
n = int(input("enter the digit"))
for i in range(n):
    a = int(input("enter the digit"))
    num.append(a)
def selectionsort(num):
    for i in range(len(num)):
        min_index = i
        for j in range(i + 1, len(num)):
            if num[j] < num[min_index]:
                min_index = j
        num[i], num[min_index] = num[min_index], num[i]
    return num
print(selectionsort(num))
'''


# Merge Sort
'''
a = []
n = int(input("Enter the number of elements: "))
for i in range(n):
    element = int(input("Enter the element: "))
    a.append(element)
print("The elements in the array are:", a)
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
merge_sort(a)
print("Sorted array is:", a)
'''


