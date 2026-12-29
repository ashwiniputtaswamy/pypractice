----------------------------------------------------------------------------------------------------------------------------------------------------------
# Python program to find the longest word in a sentence.
string = "Also try Visualize to understand code."
words = string.split()
longest = ""

for i in words:
    if len(i)>len(longest):
        longest = i
print(longest)
Output:
understand
-----------------------------------------------------------------------------------------------------------------------------------------------------------
