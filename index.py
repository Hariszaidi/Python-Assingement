### 1. Count Digits, Letters, and Special Characters

text = input("Enter a string: ")

letters = 0
digits = 0
special = 0

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1

print("Letters:", letters)
print("Digits:", digits)
print("Special characters:", special)

### 2. Numbers Divisible by 4 or 6 (But Not Both)

start = int(input("Enter start: "))
end = int(input("Enter end: "))

for i in range(start, end + 1):
    if (i % 4 == 0 or i % 6 == 0) and not (i % 4 == 0 and i % 6 == 0):
        print(i)

### 3. Count Uppercase and Lowercase Letters

text = input("Enter a sentence: ")

upper = 0
lower = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase:", upper)
print("Lowercase:", lower)

### 4. Replace Vowels with ‘*’

word = input("Enter a word: ")
new_word = ""

for ch in word:
    if ch.lower() in "aeiou":
        new_word += "*"
    else:
        new_word += ch

print(new_word)

### 5. Find Sum of Numbers Entered in a String

text = input("Enter a string: ")

total = 0

for ch in text:
    if ch.isdigit():
        total += int(ch)

print("Sum of digits:", total)

### 6. Count Words Starting with a Vowel

sentence = input("Enter a sentence: ")
words = sentence.split()

count = 0

for w in words:
    if w[0].lower() in "aeiou":
        count += 1

print("Words starting with vowel:", count)

### 7. Display Numbers with Sum of Digits Even

start = int(input("Enter start: "))
end = int(input("Enter end: "))

for num in range(start, end + 1):
    total = 0
    for d in str(num):
        total += int(d)
    if total % 2 == 0:
        print(num)

### 8. Character Frequency (Sorted Alphabetically)

text = input("Enter a string: ")

text = text.lower()
unique = ""

for ch in text:
    if ch not in unique:
        unique += ch

unique = ''.join(sorted(unique))

for ch in unique:
    count = 0
    for x in text:
        if x == ch:
            count += 1
    print(ch, ":", count)

### 9. Numbers Having 3 as a Digit


start = int(input("Enter start: "))
end = int(input("Enter end: "))

for i in range(start, end + 1):
    if "3" in str(i):
        print(i)

### 10. Complex Divisibility with Digit Logic

start = int(input("Enter start: "))
end = int(input("Enter end: "))

for num in range(start, end + 1):
    div_check = (num % 4 == 0 or num % 6 == 0) and not (num % 4 == 0 and num % 6 == 0)
    sum_digits = 0
    for d in str(num):
        sum_digits += int(d)
    if div_check and sum_digits % 2 != 0 and num % 9 != 0:
        print(num)