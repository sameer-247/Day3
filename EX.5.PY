#binary search
s = [1,2,3,4,5,6,7,8,9,10]
target = 6
start = 0
end = len(s)-1
index = -1
while(start <= end):
    middle = (start + end) // 2
    if s[middle] == target:
        index = middle
        break
    elif s[middle] < target:
        start = middle + 1
    elif s[middle] > target:
        end = middle - 1
if index != -1:
        print("Element found at index", index)
else:
        print("Element not found")
