-------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Program 1:
# Automorphic number is a natural number whose square ends with the same digits as the number itself. 
# For example, 25 is automorphic because 25^2 = 625, which ends in 25.
num = int(input("Enter the number to check automorphic: "))
square = num * num
if str(square).endswith(str(num)):
  print(f"{num} is a automorphic number")
else:
  print(f"{num} is not an automorphic number")
--------------------------------------------------------------------------------------------------------------------------------------------------------------------
Ouput 1: 
Enter the number to check automorphic: 25
25 is a automorphic number
Output 2:
Enter the number to check automorphic: 24
24 is not an automorphic number
--------------------------------------------------------------------------------------------------------------------------------------------------------------------
