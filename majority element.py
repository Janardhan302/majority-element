def majorityElement(arr):
    n=len(arr)
    d={}
    for i in range(len(arr)):
        if arr[i] in d:
            d[arr[i]]+=1
        else:
            d[arr[i]]=1
    for key,values in d.items():
        if values>n//2:
            return key
    return 1  
arr=list(map(int,input().split())) 
print(majorityElement(arr))
            
        
        