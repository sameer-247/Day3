# #forword triangle pattern
# s = int(input( "enter a number:"))
# for i  in range (1,s+1):
#     print("*"*i)
 
# reverse triangle pattern
# s = int(input("enter a number:"))
# for i in range (s, 0, -1):
#     print("   " *i)

# number triangle pattern
# s = int(input("Enter a number:"))
# for i in range(1,s + 1):
#     for j in range (1, i + 1):
#          print(j,end=" ")
#     print()


# # number triangle pattern with space (another number)
# s = int(input("enter a number :"))
# for i in range (1,s + 1):
#     n =" "
#     for j in range(1, i + 1):
#         n = n + str(j) +" "
#     print(n)

# s = int(input("Enter a number: "))
# for i in range(1, s +1):
#     print(" "*(s - i) +"* "*i)
    #      *
    #    *   *
    #   *     *    *

# hollow triangle pattern
# s = int(input("Enter a number : "))
# for i in range(1,s+1):
#     if i==1 or i==s:
#         print("* " *i) 
#     else:
#         print("*"+" "*(2*i-3)+"*")