'''
class Queue:
    def __init__(self):
        self.length=int(input("Enter the length of the queue:"))
        self.queue=[]
        self.top=-1
        self.rear=-1
    def enqueue(self):
        if self.top<(self.length):
            e=input("Enter the element to be  added:")
            if(self.top==-1 and self.rear==-1):
                self.queue.append(e)
                self.top=self.top+1
                self.rear+=1
            else:
                self.queue.append(e)
                self.rear=self.rear+1
    def dequeue(self):
        if(self.top>self.rear or self.top==self.rear==-1):
            print("Queue is empty")
        else:
            print("Popped value:",self.queue[self.top])
            self.top+=1
    def peek(self):
        if(self.top>self.rear or self.top==self.rear==-1):
            print("Queue is empty")
        else:
            print("Element entered last:",self.queue[self.rear])
    def display(self):
        if(self.top>self.rear or self.top==self.rear==-1):
            print("Queue is Empty")
        else:
            print("The queue:")
            for i in range(self.top,self.rear+1,1):
                print(self.queue[i])
ob=Queue()
ob.enqueue()
ob.enqueue()
ob.enqueue()
ob.display()
ob.peek()
ob.dequeue()
ob.display()
'''


#Movie Ticket Management using queue
'''
class Q:
    def __init__(self):
        self.n = int(input("Enter total number of tickets: "))
        self.q = []
        self.t = -1
        self.r = -1
        self.m = ["Dhurandhar", "Shiddat", "Avenger"]
    def book(self):
        if self.r < (self.n - 1):
            name = input("Enter customer name: ")
            if self.t == -1 and self.r == -1:
                self.t += 1
                self.r += 1
            else:
                self.r += 1
            mv = self.m[self.r] if self.r < len(self.m) else "No Movie"
            self.q.append((name, mv))
            print("Booked Successfully!")
            print("Ticket No:", self.r + 1)
            print("Movie:", mv)
        else:
            print("Sold Out")
    def serve(self):
        if self.t > self.r or self.t == self.r == -1:
            print("Queue Empty")
        else:
            print("Serving:", self.q[self.t][0])
            print("Movie:", self.q[self.t][1])
            print("Ticket No:", self.t + 1)
            self.t += 1
    def peek(self):
        if self.t > self.r or self.t == self.r == -1:
            print("Queue Empty")
        else:
            print("Last Booked:", self.q[self.r][0])
            print("Movie:", self.q[self.r][1])
    def show(self):
        if self.t > self.r or self.t == self.r == -1:
            print("No Bookings")
        else:
            for i in range(self.t, self.r + 1):
                print("Ticket", i + 1, ":", self.q[i][0], "-", self.q[i][1])
o = Q()
o.book()
o.book()
o.book()
o.show()
o.peek()
o.serve()
o.show()
'''

#Circular Queue Program
'''
class Circularqueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1
    def enqueue(self, data):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is full")
            return
        elif self.front == -1:
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = data
    def dequeue(self):
        if self.front == -1:
            print("Queue is empty")
            return None
        data = self.queue[self.front]

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return data
    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return
        if self.rear >= self.front:
            print("Queue:", end=" ")
            for i in range(self.front, self.rear + 1):
                print(self.queue[i], end=" ")
        else:
            print("Queue:", end=" ")
            for i in range(self.front, self.size):
                print(self.queue[i], end=" ")
            for i in range(0, self.rear + 1):
                print(self.queue[i], end=" ")
        print()
ob = Circularqueue(5)
ob.enqueue(10)
ob.enqueue(20)
ob.enqueue(30)
ob.enqueue(40)
ob.enqueue(50)
ob.display()
ob.dequeue(60)
ob.display()
'''


#Menu driven for cq
'''
class Circularqueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1
    def enqueue(self, data):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is full")
        elif self.front == -1:
            self.front = 0
            self.rear = 0
            self.queue[self.rear] = data
        else:
            self.rear = (self.rear + 1) % self.size
            self.queue[self.rear] = data
    def dequeue(self):
        if self.front == -1:
            print("Queue is empty")
        elif self.front == self.rear:
            print("Deleted:", self.queue[self.front])
            self.front = -1
            self.rear = -1
        else:
            print("Deleted:", self.queue[self.front])
            self.front = (self.front + 1) % self.size
    def display(self):
        if self.front == -1:
            print("Queue is empty")
        elif self.rear >= self.front:
            for i in range(self.front, self.rear + 1):
                print(self.queue[i], end=" ")
            print()
        else:
            for i in range(self.front, self.size):
                print(self.queue[i], end=" ")
            for i in range(0, self.rear + 1):
                print(self.queue[i], end=" ")
            print()
size = int(input("Enter size of queue: "))
ob = Circularqueue(size)
while True:
    print("1.Enqueue 2.Dequeue 3.Display 4.Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        val = int(input("Enter value: "))
        ob.enqueue(val)
    elif ch == 2:
        ob.dequeue()
    elif ch == 3:
        ob.display()
    elif ch == 4:
        break
    else:
        print("Invalid choice")
'''




