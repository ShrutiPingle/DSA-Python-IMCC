class node:
  def __init__(self,val):
    self.data=val
    self.right=None
    self.left=None
  
class bst:
  def __init__(self):
    self.root=None

  def insert(self,val):
    self.root=self.insert_node(self.root,val)
    
  def insert_node(self,root,val):
    if root is None:
      return node(val)
    if val<root.data:
      root.left=self.insert_node(root.left,val)
    if val>root.data:
      root.right=self.insert_node(root.right,val)
    return root

  def inorder(self,root):
    if root:
      self.inorder(root.left)
      print(root.data,end=" ")
      self.inorder(root,right)

  def preorder(self,root):
    if root:
      print(root.data,end=" ")
      self.preorder(root.left)
      self.preorder(root,right)

  def postorder(self,root):
    if root:
      self.postorder(root.left)
      self.postorder(root,right)  
      print(root.data,end=" ")  

  def