'''
class Stack:
    def __init__(self):
        self.stack=[]
    def push(self):
        e=input("Enter the values:")
        self.stack.append(e)
    def pop(self):
          if not(self.stack):
               print("Underflow")
          else:
               self.stack.pop()
    def peek(self):
         print("top elements=",self.stack[-1])
    def display(self):
         l=len(self.stack)
         end=0-l-1
         for i in range(-1,end,-1):
              print(self.stack[i])
ob=Stack()
ob.push()
ob.push()
ob.push()
ob.display()
ob.pop()
ob.display()
ob.peek()
ob.display()
'''


'''
class Palindrome:
    def __init__(self):
        self.word=input("Enter the word:")
        self.stack=[]
        self.copy=[]
        self.rev=[]
    def push(self):
        for ch in self.word:
            self.stack.append(ch)
            self.copy.append(ch)
    def palin(self):
        while(len(self.stack)!=0):
            self.rev.append(self.stack.pop())
        if self.rev==self.copy:
            print("Palindrome")
        else:
            print("Not palindrome")
ob=Palindrome()
ob.push()
ob.palin()
'''



class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self):
        e=input("Enter the element to be added:")
        newnode=Node(e)
        newnode.next=self.top
        self.top=newnode
    def pop(self):
        if self.top==None:
            print("Underflow")
        else:
            popped=self.top.data 
            self.top=self.top.next
            print("Element removed:",popped)
    def display(self):
        temp=self.top
        while temp.next:
            print(temp.data)
            temp=temp.next
        print("All values printed")
ob=Stack()
ob.push()
ob.push()
ob.push()
ob.display()
ob.pop()
ob.display()
