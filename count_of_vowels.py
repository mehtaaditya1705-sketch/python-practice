def count_vowels(text):
    count=0
    vowels="aeiouAEIOU"
    for i in text:
        if i in vowels:
            count+=1
    return count
print(count_vowels("aditya mehta"))