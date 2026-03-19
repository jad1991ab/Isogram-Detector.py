word = input()

#An isogram is a word that has no repeating letters

#validation:

def check_duplicates(word):
    seen_chars = []
    for char in word:
        if char in seen_chars:
            return True # وجدنا تكرار
        seen_chars.append(char)
    return False # لا يوجد تكرار

if  check_duplicates(word):
    print("false")

else:
    print("true")
     