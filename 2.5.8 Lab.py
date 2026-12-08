# Anagram Checker
str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")
# Remove spaces and convert to upper case
str_1 = str_1.replace(' ', '').upper()
str_2 = str_2.replace(' ', '').upper()
# Convert to a list, sort it, and join it back into a string
str_1 = ''.join(sorted(list(str_1)))
str_2 = ''.join(sorted(list(str_2)))
# Empty strings are not anagrams
if len(str_1) > 0 and str_1 == str_2:
    print("Anagram")
else:
    print("Not an anagram...")
