# time=float(input("Enter the time:"))
# if time<=9:
#   print("You can enter")
# else:
#   print("Get out")


# list=["mango","apple","banana"]
# print(list[0])

#Slicing
# a=([10,20,3,5,7,9,0,1,4,6])
# s=a[0:10:2]
# s=a[:7]
# s=a[0:]
# print(s)

#Prime Number

'''n = int(input("Enter a number:"))
if n > 1:
    for i in range(2, int(n / 2) + 1):
        if (n % i) == 0:
            print("The number is not prime")
            break
    else:
        print("The number is prime")
else:
    print("The number is not prime")'''


#Fibonacci Number
'''n=int(input("Enter :"))
a=0
b=1
for i in range(n):
    print(a)
    c = a + b
    a = b
    b = c'''

#Sum of n natural  numbers

'''n=int(input("Enter :"))
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)'''

#Armstrong

# n=int(input("Enter a number:"))
# temp=n
# s=0
# while temp>0:
#     d=temp%10
#     s=s+d**len(str(n))
#     temp=temp//10
# if s==n:
#     print("The number is armstrong")
# else:
#     print("The number is not an armstrong")


# n=int(input())
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)


'''def sum_numbers(*numbers):
    total = sum(numbers)
    print(f"Sum:{total}")
sum_numbers(1,2,3,4,5)'''


# Linked List

'''class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
ob=Node(10)
ob1=Node(20)
ob2=Node(30)
ob.next=ob1
ob1.next=ob2

print(ob.data)
print(ob1.data)
print(ob2.data)
print(ob2.next)
# curr=ob
# while curr:
#     print(curr.data)
#     curr=curr.next
'''

#1. Find all pairs whose sum is equal to the given number
'''
arr=[10,4,5,7,1,8,2,3]
t=7
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==t:
            print(arr[i],arr[j])
'''

'''
# KADANE"S ALGORITHM

arr=[-2,-1,0,1,4,6,1,-6]
curr_sum=arr[0]
max_sum=arr[0]
for i in range(1,len(arr)):
    curr_sum=max(arr[i],curr_sum+arr[i])
    max_sum=max(max_sum,curr_sum)
print("Maximum Sum:",max_sum)
'''

'''
#2. Sort the array without using built in sort function

arr=[1,4,7,3,8]
n=len(arr)
for i in range(n):
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print(arr)
'''

#3. Find the union of 2 array
'''
arr1=[1,2,3,4,5]
arr2=[3,4,5,9,6]
union=[]
for num in arr1:
    if num not in union:
        union.append(num)
for num in arr2:
    if num not in union:
        union.append(num)
print(union)
'''

#4. Find the first non repeating element in an array
'''
arr = [4, 5, 1, 2, 0, 4]

for i in range(len(arr)):
    count = 0
    for j in range(len(arr)):
        if arr[i] == arr[j]:
            count += 1
    if count == 1:
        print("First Non-Repeating Element:", arr[i])
        break
'''

#5. Rearrange the array so that positive and negative number alternate
'''
arr = [1, 2, -3, -4, -1, 4]
positive = []
negative = []
for num in arr:
    if num >= 0:
        positive.append(num)
    else:
        negative.append(num)
result = []
i = j = 0
while i < len(positive) and j < len(negative):
    result.append(positive[i])
    result.append(negative[j])
    i += 1
    j += 1
while i < len(positive):
    result.append(positive[i])
    i += 1
while j < len(negative):
    result.append(negative[j])
    j += 1
print(result)
'''

#Palindrome using two pointers
'''
s = input("Enter a string: ")
left = 0
right = len(s) - 1
while left < right:
    if s[left] != s[right]:
        print("Not Palindrome")
        break
    left += 1
    right -= 1
else:
    print("Palindrome")
'''

# remove duplicates from sorted array
'''
arr = [1, 1, 2, 2, 3, 4, 4, 5]
i = 0
for j in range(1, len(arr)):
    if arr[i] != arr[j]:
        i += 1
        arr[i] = arr[j]
print("Unique elements:", arr[:i+1])
print("Count:", i + 1)
'''

# merge two sorted array
'''
arr1 = [1, 3, 5]
arr2 = [2, 4, 6]
merged = sorted(arr1 + arr2)
print(merged)
'''

# square of sorted array
'''
arr = [-4, -1, 0, 3, 10]
for i in range(len(arr)):
    arr[i] = arr[i] * arr[i]
arr.sort()
print(arr)
'''

#Trapping rain water
'''
arr = [4,2,0,3,2,5]
left = 0
right = len(arr) - 1
leftMax = 0
rightMax = 0
water = 0
while left < right:
    if arr[left] < arr[right]:
        if arr[left] >= leftMax:
            leftMax = arr[left]
        else:
            water += leftMax - arr[left]
        left += 1
    else:
        if arr[right] >= rightMax:
            rightMax = arr[right]
        else:
            water += rightMax - arr[right]
        right -= 1
print("Water =", water)
'''

#LINKED LIST
'''class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
#Creating nodes
node1=Node(10)
node2=Node(20)
node3=Node(30)
#Connecting the nodes
node1.next=node2
node2.next=node3
#Traversing the linked list
current=node1
while current is not None:
    print(current.data)
    current=current.next
    '''

#Insertion at the beginning
'''
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def insert_beginning(self, data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def display(self):
        current=self.head
        while current:
            print(current.data, end="->")
            current=current.next
        print("None")
l1=Linkedlist()
n=int(input("Enter number of nodes:"))
for i in range(n):
    data=int(input("Enter data:"))
    l1.insert_beginning(data)
print("Linked List:")
l1.display()
'''

# Deletion at the beginning
'''
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def insert_beginning(self, data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return
        deleted_node=self.head
        self.head=self.head.next
        deleted_node=None
    def display(self):
        current=self.head
        while current:
            print(current.data, end="->")
            current=current.next
        print("None")
l1=Linkedlist()
n=int(input("Enter number of nodes:"))
for i in range(n):
    data=int(input("Enter data:"))
    l1.insert_beginning(data)
print("Linked List before deletion:")
l1.display()    
l1.delete_beginning()
print("Linked List after deletion:")
l1.display()
'''

# Insertion at the end
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
    data = int(input("Enter data: "))
    l1.insert_end(data)
print("Linked List:")
l1.display()
'''

# Deletion at the end
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next is None:
            self.head = None
            return
        current = self.head
        while current.next.next:
            current = current.next
        current.next = None
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_end(30)
l1.insert_end(40)
print("Before Deletion:")
l1.display()
l1.delete_end()
print("After Deletion:")
l1.display()
'''

# Deletion at a specific position
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def delete_position(self, pos):
        if self.head is None:
            print("List is empty")
            return
        if pos == 0:
            self.head = self.head.next
            return
        current = self.head
        for i in range(pos - 1):
            if current is None or current.next is None:
                print("Invalid Position")
                return
            current = current.next
        if current.next is None:
            print("Invalid Position")
            return
        current.next = current.next.next
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_end(30)
l1.insert_end(40)
print("Before Deletion:")
l1.display()
pos = int(input("Enter position to delete: "))
l1.delete_position(pos)
print("After Deletion:")
l1.display()
'''

# Insertion at a specific position
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def insert_position(self, pos, data):
        new_node = Node(data)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for i in range(pos - 1):
            if current is None:
                print("Invalid Position")
                return
            current = current.next
        if current is None:
            print("Invalid Position")
            return
        new_node.next = current.next
        current.next = new_node
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_end(40)
print("Before Insertion:")
l1.display()
pos = int(input("Enter position: "))
data = int(input("Enter data: "))
l1.insert_position(pos, data)
print("After Insertion:")
l1.display()
'''

#Search for an element in a linked list
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def search(self, key):
        current = self.head
        position = 0
        while current:
            if current.data == key:
                print("Element found at position", position)
                return
            current = current.next
            position += 1
        print("Element not found")
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_end(30)
l1.insert_end(40)
l1.display()
key = int(input("Enter element to search: "))
l1.search(key)
'''


# Floyd cycle detection algorithm
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def has_cycle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next # Move fast pointer by two steps
            if slow == fast:
                return True
        return False
l1 = LinkedList()
n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)
l1.head = n1
n1.next = n2
n2.next = n3
n3.next = n4
# n4.next = n2  # Creating a cycle for testing
n4.next=None  # No cycle
if l1.has_cycle():
    print("Cycle Detected")
else:
    print("No Cycle")
'''

# Swap two nodes without swapping nodes
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def swap_nodes(self, x, y):

        if x == y:
            return
        prevX = None
        currX = self.head

        while currX and currX.data != x:
            prevX = currX
            currX = currX.next

        prevY = None
        currY = self.head

        while currY and currY.data != y:
            prevY = currY
            currY = currY.next

        if currX is None or currY is None:
            print("Element not found")
            return

        if prevX:
            prevX.next = currY
        else:
            self.head = currY

        if prevY:
            prevY.next = currX
        else:
            self.head = currX

        currX.next, currY.next = currY.next, currX.next
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
l1.insert_end(10)
l1.insert_end(20)
l1.insert_end(30)
l1.insert_end(40)
l1.insert_end(50)
print("Before Swapping:")
l1.display()
l1.swap_nodes(20, 40)
print("After Swapping:")
l1.display()
'''
#Write a program to reverse a linked list
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next
        self.head = prev
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
    data = int(input("Enter data: "))
    l1.insert_end(data)
print("Original Linked List:")
l1.display()
l1.reverse()
print("Reversed Linked List:")
l1.display()
'''

# Write a program to move the last element to the front of a linked list
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def move_last_to_front(self):
        if self.head is None or self.head.next is None:
            return
        second_last = None
        last = self.head
        while last.next:
            second_last = last
            last = last.next
        second_last.next = None
        last.next = self.head
        self.head = last
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
    data = int(input("Enter data: "))
    l1.insert_end(data)
print("Original Linked List:")
l1.display()
l1.move_last_to_front()
print("After Moving Last Node to Front:")
l1.display()
'''
# Write a program to delete alternate nodes in a linked list
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def delete_alternate(self):
        current = self.head
        while current and current.next:
            current.next = current.next.next
            current = current.next
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l1 = LinkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
    data = int(input("Enter data: "))
    l1.insert_end(data)
print("Original Linked List:")
l1.display()
l1.delete_alternate()
print("After Deleting Alternate Nodes:")
l1.display()
'''

# Stack implementing using list
'''
class Stack:
    def __init__(self):
        self.stack = []
    def push(self, item):
        self.stack.append(item)
        print(item,"pushed into stack")
    def pop(self):
        if len(self.stack)==0:
            print("Stack underflow")
        else:
            print("popped element:",self.stack.pop())
    def peek(self):
        if len(self.stack)==0:
            print("Stack is empty")
        else:
            print("Top element:",self.stack[-1])
    def display(self):
        if len(self.stack)==0:
            print("Stack is empty")
        else:
            print("Stack elements:",self.stack)
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.display()
s.peek()
s.pop()
s.display()
'''
# Reverse a stack using recursion
'''
class Stack:
    def __init__(self):
        self.stack = []
    def push(self, item):
        self.stack.append(item)
    def pop(self):
        if len(self.stack) == 0:
            print("Stack Underflow")
            return None
        return self.stack.pop()
    def display(self):
        print(self.stack)
    def reverse(self):
        temp = []
        while self.stack:
            temp.append(self.stack.pop())
        self.stack = temp
s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
print("Original Stack:")
s.display()
s.reverse()
print("Reversed Stack:")
s.display()
'''


#DeQueue
'''
queue = list(map(int, input("Enter elements: ").split()))
if len(queue) == 0:
    print("Queue is empty")
else:
    removed=queue.pop(0)
    print("Deleted element:", removed)
    print("Updated Queue:",queue)
'''

# Reverse Queue
'''
def reverse_queue(queue):
    if len(queue) == 0:
        return
    removed = queue.pop(0)
    reverse_queue(queue)
    queue.append(removed)
def display_queue(queue):
    print("Queue:", queue)
current_queue = list(map(int, input("Enter elements of the queue: ").split()))
print("Original Queue:")
display_queue(current_queue)
reverse_queue(current_queue)
print("Reversed Queue:")
display_queue(current_queue)
'''

# wap to rotate a queue by K positions
'''
from collections import deque
queue=deque([10,20,30,40,50])
k=2
for i in range(k):
    queue.append(queue.popleft())
print("Rotated Queue:",list(queue))
'''

# Separate Even and Odd Elements into Two Queues
'''
from collections import deque
queue = deque(map(int, input("Enter queue elements: ").split()))
even_queue = deque()
odd_queue = deque()
while queue:
    element = queue.popleft()
    if element % 2 == 0:
        even_queue.append(element)
    else:
        odd_queue.append(element)
print("Even Queue:", *even_queue)
print("Odd Queue:", *odd_queue)
'''

