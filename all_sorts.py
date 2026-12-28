# bubble
# arr=[5,3,8,4,2]
# def bubble(arr):
#   n=len(arr)
#   for i in range(n-1):
#     for j in range(n-i-1):
#       if arr[j]>arr[j+1]:
#         temp=arr[j]
#         arr[j]=arr[j+1]
#         arr[j+1]=temp
  
#   return arr

# print(bubble(arr))



#merge-------------------------------
# def merge(arr):
#   if len(arr)<=1:
#     return arr

#   mid=len(arr)//2

#   left=arr[:mid]
#   right=arr[mid:]

#   left=merge(left)
#   right=merge(right)

#   result=[]

#   i=0
#   j=0

#   while i<len(left) and j<len(right):
#     if left[i]<=right[j]:
#       result.append(left[i])
#       i+=1

#     else:
#       result.append(right[j])
#       j+=1

#   while i<len(left):
#     result.append(left[i])
#     i+=1

#   while j<len(right):
#     result.append(right[j])
  
#   return result

# arr=[8,3,5,2]  
# print(merge(arr))

#----------------------------QUICK
def partition(arr, low, high):
  p=arr[low]
  i=low+1
  j=high
  while True:
    while i<=j and arr[i]<=p:
      i+=1
    while i<=j and arr[j]>=p:
      j-=1
    if i<=j:
      arr[i],arr[j]=arr[j],arr[i]
    else:
      break
  arr[low],arr[j]=arr[j],arr[low]
  return j

def Quick(arr,low,high):
  if low<high:
    p=partition(arr,low,high)
    Quick(arr,low,p-1)
    Quick(arr,p+1,high)

arr=[5,8,1,2,6,3,9]
Quick(arr,0,len(arr)-1)
print(arr)