# To search unique number
s = [8,9,7,6,5,7,8,9,6]
first_sum = sum(s)
second_sum = sum(set(s)) *2
res = second_sum - first_sum
print(res)
