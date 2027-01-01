------------------------------------------------------------------------------------------------------------------------------------------------------------------
# A pangram (or holoalphabetic sentence) is a sentence, phrase, or word that uses every letter of a given alphabet at least once.
s = "The quick brown fox jumps over the lazy dog"
s = s.lower()

for i in "abcdefghijklmnopqrstuvwxyz":
    if i not in s:
        print("Not pangram")
        break
else:
    print("Pangram")
Output:
Pangram
------------------------------------------------------------------------------------------------------------------------------------------------------------------
