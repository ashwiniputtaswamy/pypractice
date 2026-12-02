# Check Pronic Number in Python
# A pronic number is a special number made by multiplying two consecutive integers, like 6 (2×3) or 20 (4×5). 
# These numbers are also called oblong numbers and are fun to work with in programming.
def is_pronic(num):
  for i in range(num):
    if i*(i+1) == num:
      return True
  return False

print(is_pronic(90))
Output:
True
