# python program to count the vowels in the string using functions
def vowel_count():
    text = input("enter string: ")
    count = 0
    vowels = 'aeiouAEIOU'
    
    for char in text:
        if char in vowels:
            count += 1
    return count    
            
print(vowel_count())

# Function becomes reusable. You can pass any string (not just user input)
def vowel_count(text):
    count = 0
    vowels = 'aeiouAEIOU'
    
    for char in text:
        if char in vowels:
            count += 1
    return count    
            
text = input("enter string: ")
print(vowel_count(text))

# vowel count program which is easy one
s = "Artificial Intelligence"
s=s.lower()
count = 0
for i in s:
    if i in "aeiou":
        count = count + 1
print(count)
