-----------------------------------------------------------------------------------------------------------------------------------------------------------------
# program 1: python program to convert binary value to decimal value using simple syntax
binary_value = "101"
decimal_value = 0
power = 0
for digit in binary_value[::-1]:
  decimal_value = decimal_value + int(digit)*2**power
  power = power + 1
print(decimal_value)
------------------------------------------------------------------------------------------------------------------------------------------------------------------
Output: 5
------------------------------------------------------------------------------------------------------------------------------------------------------------------
# program 2: python program to convert binary value to decimal value using functions
def binary_to_decimal(binary):
  decimal = 0
  power = 0
  for digit in binary[::-1]:
    decimal += int(digit)*2**power
    power += 1
  return decimal
decimal = binary_to_decimal("1001")
print(decimal)
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
Output: 9
-----------------------------------------------------------------------------------------------------------------------------------------------------------------

