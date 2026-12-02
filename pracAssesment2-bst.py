class node:
  def __init__(self,data):
    self.data=data
    self.left=None
    self.right=None

class bst:
  def __init__(self):
    self.root=None
    self.cnt=0

  def insert(self,data):
    self.root=self.insert_node(self.root,data)
    self.cnt+=1

  def insert_node(self,root,data):
    if root is None:
      return node(data)
    if data<root.data:
      root.left=self.insert_node(root.left,data)
    else:
      root.right=self.insert_node(root.right,data)
    return root

  def inorder(self,root):
    if root is not None:
      self.inorder(root.left)
      print(root.data,end=" ")
      self.inorder(root.right)

  def findmax(self):
    if self.root is None:
      return None
    temp=self.root
    while temp.left is not None:
      temp=temp.left
    return temp.data

  def findmax(self):
    if self.root is None:
      return None
    temp=self.root
    while temp.right is not None:
      temp=temp.right
    return temp.data

  def cnt_abve_50(self,root):
    if root is None:
      return 0
    if root.data>50:
      cnt=1
    else:
      cnt=0
    return(cnt+ self.cnt_abve_50(root.left)+self.cnt_abve_50(root.right))

  def search(self,key):
    temp=self.root
    while temp is not None:
      if temp.data==key:
        return True
      elif key<temp.data:
        temp=temp.left
      else:
        temp=temp.right
    return False
  
  def cal_sum(self,root):
    if root is None:
      return 0
    return (root.data+self.cal_sum(root.left)+self.cal_sum(root.right))

  def avrg(self):
    tot=self.cal_sum(self.root)
    if self.cnt==0:
      return 0
    return tot/self.cnt

b1=bst()
b1.insert(10)
b1.insert(20)
b1.insert(30)
b1.insert(40)