# 1. Remove all + characters
text1 = "+++Python+++"
print("1.", text1.replace("+", ""))

# 2. Replace "thon" with "Script"
text2 = "Python Programming"
print("2.", text2.replace("thon", "Script"))


# 3. Count letter "o"
text3 = "Python Programming"
print("3.", text3.count("o"))

# 4. Find index of "Prog"
text4 = "Python Programming"
print("4.", text4.find("Prog"))

# 5. Convert Hello World
text5 = "Hello World"
print("5. Uppercase:", text5.upper())
print("   Lowercase:", text5.lower())
print("   Swapcase:", text5.swapcase())

# 6. Using variables
name = "mohan"
age = 18
print("6. My name is", name, "and I am", age, "years old.")

# 7. Compare kiwi and banana
a = "kiwi"
b = "banana"
print("7.", a > b)

# 8. ASCII value of Z
character = "Z"
print("8.", ord(character))

# 9. Remove leading and trailing spaces
text9 = "   Python     "
print("9.", text9.strip())


# 10. Check digit, alphabet and alphanumeric
text10 = "12345"
print("10. Digit:", text10.isdigit())
print("    Alphabet:", text10.isalpha())
print("    Alphanumeric:", text10.isalnum())