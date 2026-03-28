# Write a Program to check if a number is the power of 2.

num = int(input("Enter a positive integer: "))

while num <=0:
    print("Enter a valid integer.")
    num = int(input("Enter a positive integer: "))

# temp = num
# count = 0

# for i in range():
#     temp >> 1*i
#     if temp == 1:
#         count += 1
#     else:
#         pass

# temp = num

# if count == 1:
#     while num != 1:

if num & (num-1) == 0:
    print("The number is a power of two.")
else:
    print("The number is not a power of two.")