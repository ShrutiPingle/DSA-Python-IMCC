class Node:
  def __init__(self,val):
    self.data=val
    self.next=None

class Queue:
  def __init__(self):
    self.front=None
    self.rear=None

  def enqueue(self,val):
    new_node=Node(val)
    if self.rear is None:
      self.front=self.rear=new_node
      return
    self.rear.next=new_node
    self.rear=new_node

  def dequeue(self):
    if self.front is None:
      print("Queue is empty")
      return
    temp=self.front
    self.front=self.front.next
    if self.front is None:
      self.rear=None
    return temp.data

  def traverse(self):
    if self.front is None:
      print("Queue is empty")
      return
    temp=self.front
    while temp:
      print(temp.data,end="<-")
      temp=temp.next
    print()

q1=Queue()

q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)
q1.enqueue(40)

q1.traverse()

print("dequed value: ",q1.dequeue())
q1.traverse()