class Node:
  def __init__(self,data):
    self.data=data
    self.next=None

class sll:
  def __init__(self):
    self.head=None

  def append(self,val):
    newNode=Node(val)
    if not self.head:
      self.head=newNode
      return
    temp=self.head
    while temp.next:
      temp=temp.next
    temp.next=newNode
    
  def traverse(self):
    temp=self.head
    while temp:
      print(temp.data,end="->")
      temp=temp.next
  
  def insert_at(self,val,pos):
    newNode=Node(val)
    if pos==0:
      newNode.next=self.head
      self.head=newNode
      return
    temp=self.head
    cnt=0
    while temp is not None and cnt<pos-1:
      temp=temp.next
      cnt+=1
    if temp is None:
      print("position out of range")
      return
    newNode.next=temp.next
    temp.next=newNode

  def deleteNode(self,val):
    temp=self.head
    if temp and temp.data==val:
      self.head=temp.next
      temp=None
    prev=None
    while temp and temp.data!=val:
      prev=temp
      temp=temp.next
    if temp :
      prev.next=temp.next
      temp=None

  def search(self,key):
    temp=self.head
    while temp and temp.data!=key:
      temp=temp.next
    if temp:
      print(f"{key found}")
      return

sl=sll()

sl.append(10)
sl.append(20)
sl.append(30)
sl.append(40)

sl.traverse()

sl.insert_at(25,2)
print()
sl.traverse()