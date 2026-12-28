class node:
  def __init__(self,val):
    self.data=val
    self.right=None
    self.left=None
  
class bst:
  def __init__(self):
    self.root=None
    self.cnt=0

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
      self.inorder(root.right)

  def preorder(self,root):
    if root:
      print(root.data,end=" ")
      self.preorder(root.left)
      self.preorder(root.right)

  def postorder(self,root):
    if root:
      self.postorder(root.left)
      self.postorder(root.right)  
      print(root.data,end=" ")  

  def search(self,key):
    temp=self.root
    while temp:
      if temp.data==key:
        return True
      elif key<temp.data:
        temp=temp.left
      else:
        temp=temp.right
    return False

  def cnt_leaf_nodes(self,rt):
    if rt is None:
      return
    else:
      self.cnt_leaf_nodes(rt.left)
      if rt.left is None and rt.right is None:
        self.cnt+=1
      self.cnt_leaf_nodes(rt.right)

  def level_order_disp(self,rt):
    if rt is None:
      print("BST EMPTY")
      return
    arr=[]
    cnt=0
    level=0
    arr.append(rt)
    while(cnt<len(arr)):
      node_cnt=len(arr)-cnt
      print("level:",level,end="= ")
      for i in range(node_cnt):
        temp=arr[cnt]
        cnt+=1
        print(temp.data,end=" ")
        if temp.left:
          arr.append(temp.left)
        if temp.right:
          arr.append(temp.right)
      level+=1
        

b1=bst()

b1.insert(50)
b1.insert(30)
b1.insert(55)
b1.insert(20)
b1.insert(40)

b1.inorder(b1.root)
print()
# b1.preorder(b1.root)
# print()
# b1.postorder(b1.root)

print("searching: ",b1.search(55))

b1.cnt_leaf_nodes(b1.root)
print("TOtal leaf nodes:", b1.cnt)

b1.level_order_disp(b1.root)