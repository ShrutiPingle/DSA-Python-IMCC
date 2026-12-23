arr=[]
num=int(input("Qucik sort||enter no. of elements: "))

for i in range(num):
    n=int(input(f"enter no.{i+1}: "))
    arr.append(n)

def partition(arr,low,high):
  pivot=arr[low]
  i=low+1
  j=high
  while i<=j:
    while i<=high and arr[i]<=pivot:
      i=i+1
    while j>=low and arr[j]>pivot:
      j=j-1
    if i < j:
      arr[i],arr[j]=arr[j],arr[i]
    else:
      break
  arr[low],arr[j]=arr[j],arr[low]
  return j

def Qsort(arr,low,high):
    if low < high:
        p=partition(arr,low,high)
        Qsort(arr,low,p-1)
        Qsort(arr,p+1,high)

print("Original array:",arr)
Qsort(arr,0,len(arr)-1)
print("Sorted array:",arr)

#Q3

arr2=[]
num=int(input("Bubble sort & binary search||enter no. of elements: "))

for i in range(num):
    n=int(input(f"enter no.{i+1}: "))
    arr2.append(n)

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

print("Og array:",arr2)
Bsort(arr2)
print("Bubble sorted array:",arr2)
key=int(input("enter element to search: "))
res=binaryS(arr2,key)
if res != -1:
  print("element found at position:",res+1)
else:
  print("element not found")