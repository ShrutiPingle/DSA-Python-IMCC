#Q2
arr=[]
num=int(input("enter no. of elements: "))

for i in range(num):
    n=int(input(f"enter no.{i+1}: "))
    arr.append(n)
cnt1=0
cnt2=0

def partition(arr,low,high):
  global cnt1,cnt2
  cnt1+=1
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
      cnt2+=1
    else:
      break
  if low!=j:
    arr[low],arr[j]=arr[j],arr[low]
    cnt2+=1
  return j

def Qsort(arr,low,high):
    if low < high:
        p=partition(arr,low,high)
        Qsort(arr,low,p-1)
        Qsort(arr,p+1,high)

print("Og array:",arr)
Qsort(arr,0,len(arr)-1)
print("sorted array:",arr)
print("no.of partitions:",cnt1)
print("no.of swaps:",cnt2)
