def OddOccuring(arr):
    res = 0
    for element in arr : 
        res = res ^ element
    return res
arr = []
n = int(input("enter arrey size:"))
while(n):
    num = int(input("enter number:"))
    arr.append(num)
    n-=1
print("Oddoccuring number is ",OddOccuring(arr))