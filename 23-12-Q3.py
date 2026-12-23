#Q3
arr=[]
num=int(input("enter no. of elements: "))

for i in range(num):
    n=int(input(f"enter no.{i+1}: "))
    arr.append(n)

def Bsort(arr):
  n=len(arr)
  for i in range(n):
    for j in range(0,n-i-1):
      if arr[j]>arr[j+1]:
        temp=arr[j]
        arr[j]=arr[j+1]
        arr[j+1]=temp
  return arr

def binaryS(arr,key):
  low=0
  high=len(arr)-1
  while low<=high:
    mid=(low+high)//2
    if arr[mid]==key:
        return mid
    elif arr[mid]<key:
        low=mid+1
    else:
        high=mid-1
  return -1

print("Og array:",arr)
Bsort(arr)
print("Bubble sorted array:",arr)
key=int(input("enter element to search: "))
res=binaryS(arr,key)
if res != -1:
  print("element found at position:",res+1)
else:
  print("element not found")