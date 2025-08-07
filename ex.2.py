#factorial of number
s = int(input("enter a number:"))
fact = 1
for i in range(s,0,-1):
    fact =fact * i
print (fact)