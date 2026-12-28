
word =(input("enter your word"))
checked = ""
count = 0

for letter in word:
    if letter not in checked:
       
        for ch in word:
            if ch == letter:
                count += 1
            print(letter,"=",count)
            
