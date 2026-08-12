'''
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def display(self):
        print(self.data," ",self.next)
ob=Node(10)
ob.disp()
'''


'''
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linkedlist:
     def __init__(self):
         self.head=None
     def addelement(self):
         e=int(input("enter the element:"))
         newNode=Node(e)
         if not self.head:
             self.head=newNode
             return
         temp=self.head
         while temp.next:
             temp=temp.next
         temp.next=newNode
     def insertatbeg(self):
         e=int(input("enter the new element:"))
         newNode=Node(e)
         if not self.head:
             self.head=newNode
             return
         newNode.next=self.head
         self.head=newNode
     def display(self):
         temp = self.head
         while temp:
             print(temp.data," ")
             temp=temp.next
         print("all elements printed")
l1=Linkedlist()
l1.addelement()
l1.addelement()
l1.addelement()
l1.display()
'''


'''
def deleteelement(self):
    e=int(input("Enter the element to be deleted"))
    temp=self.head
    if temp and temp.data==e:
        self.head=temp.next
        temp=None
        return
    while temp and temp.data!=e:
        prev=temp
        temp=temp.next
    if not temp:
        return
    prev.next=temp.next
    temp=None
def display(self):
    temp=self.head
    while temp:
        print(temp.data," ")
        temp=temp.next
    print("ALL element printed")
l1=Linkedlist()
l1.addelement()
l1.addelement()
l1.addelement()
l1.display()
'''


#Menu driven for student using doubly linked list
'''
class Node:
    def __init__(self, name, usn, cgpa):
        self.name = name
        self.usn = usn
        self.cgpa = cgpa
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def addelement(self):
        name = input("Enter student name: ")
        usn = input("Enter USN: ")
        cgpa = float(input("Enter CGPA: "))

        newnode = Node(name, usn, cgpa)

        if self.head is None:
            self.head = newnode
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = newnode
        newnode.prev = temp

    def insertatbegin(self):
        name = input("Enter student name: ")
        usn = input("Enter USN: ")
        cgpa = float(input("Enter CGPA: "))

        newnode = Node(name, usn, cgpa)

        if self.head is None:
            self.head = newnode
            return

        newnode.next = self.head
        self.head.prev = newnode
        self.head = newnode
    def display(self):
        if self.head is None:
            print("List is empty")
            return
        temp = self.head
        while temp:
            print("Name :", temp.name)
            print("USN  :", temp.usn)
            print("CGPA :", temp.cgpa)
            temp = temp.next
        print("All student records printed")

    def display_reverse(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        while temp:
            print("Name :", temp.name)
            print("USN  :", temp.usn)
            print("CGPA :", temp.cgpa)
            temp = temp.prev
        print("All student records printed in reverse")

dll = DoublyLinkedList()

while True:
    print("\n1.Insert at End\n2.Insert at Beginning\n3.Display\n4.Display in Reverse\n5.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        dll.addelement()
    elif choice == 2:
        dll.insertatbegin()
    elif choice == 3:
        dll.display()
    elif choice == 4:
        dll.display_reverse()
    elif choice == 5:
        print("Exiting program...")
        break
    else:
        print("Invalid choice")
'''


