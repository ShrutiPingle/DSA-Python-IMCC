arr=[28,17,44,5,10,81,11]

cnt1=0
cnt2=0

def mergeS(arr):
    global cnt1,cnt2
    if len(arr)<=1:
        return arr
    cnt1+=1
    mid=len(arr)//2
    left=mergeS(arr[:mid])
    right=mergeS(arr[mid:])
    result=[]
    i=0
    j=0
    while i<len(left) and j<len(right):
        cnt2+=1
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while i<len(left):
        result.append(left[i])
        i+=1
    while j<len(right):
        result.append(right[j])
        j+=1
    return result

print("Og array:",arr)
sarr=mergeS(arr)
print("sorted array:",sarr)
print("No.of Partitons:",cnt1)
print("No.of comparisions:",cnt2)