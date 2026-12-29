#----------------------Quick
# def partition(arr,low,high):
#   p=arr[low]
#   i=low+1
#   j=high

#   while True:
#     while i<=j and arr[i]<=p:
#       i+=1
#     while i<=j and arr[j]>=p:
#       j-=1
#     if i<=j:
#       arr[i],arr[j]=arr[j],arr[i]
#     else:
#       break
#   arr[low],arr[j]=arr[j],arr[low]
#   return j

# def Quick(arr,low,high):
#   if low<high:
#     p=partition(arr,low,high)
#     Quick(arr,low,p-1)
#     Quick(arr,p+1,high)

# arr=[5,1,6,2,8,4]
# Quick(arr,0,len(arr)-1)
# print(arr)

#bubble-------------------------
# def bubble(arr):
#   n=len(arr)
#   for i in range(n-1):
#     for j in range(n-i-1):
#       if arr[j]>arr[j+1]:
#         temp=arr[j]
#         arr[j]=arr[j+1]
#         arr[j+1]=temp
#   return arr

# arr=[5,1,6,2,8,4]
# res=bubble(arr)
# print(res)

#--------------merge
# def merge(arr):
#   if len(arr)<=1:
#     return arr

#   mid=len(arr)//2

#   left=arr[ :mid]
#   right=arr[mid: ]

#   left=merge(left)
#   right=merge(right)

#   res=[]
#   i=0
#   j=0

#   while i<len(left) and j<len(right):
#     if left[i]<=right[j]:
#       res.append(left[i])
#       i+=1
#     else:
#       res.append(right[j])
#       j+=1

#   while i<len(left):
#     res.append(left[i])
#     i+=1
#   while j<len(right):
#     res.append(right[j])
#     j+=1
#   return res

# arr=[5,1,6,2,8,4]
# sarr=merge(arr)
# print(sarr)

#-------------------------binary search
def binary_search(arr,key):
  left,right=0,len(arr)
  while left<=right:
    mid=(left+right)//2
    if arr[mid]==key:
      return mid
    elif arr[mid]<key:
      left=mid+1
    else:
      right=mid-1
  return -1

arr=[1, 2, 4, 5, 6, 8]
print(arr[binary_search(arr,6)])