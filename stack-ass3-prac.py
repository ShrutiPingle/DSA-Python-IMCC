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
