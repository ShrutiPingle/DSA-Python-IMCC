class Node:
  def __init__(self,data):
    self.data=data
    self.next=None

class stack:
  def __init__(self):
    self.top=None

  def push(self,val):
    newNode=Node(val)
    newNode.next=self.top
    self.top=newNode

  def pop(self):
    if not self.top:
      print("stack underflow")
      return None
    popped=self.top.data
    temp=self.top
    self.top=self.top.next
    temp=None
    return popped
    
  def traverse(self):
    if self.top is None:
      print("stack is empty")
      return
    temp=self.top
    while temp:
      print(temp.data,end="->")
      temp=temp.next
    print()

s1=stack()

s1.push(10)
s1.push(20)
s1.push(30)
s1.push(40)

s1.traverse()

print("popped element: ",s1.pop())
s1.traverse()