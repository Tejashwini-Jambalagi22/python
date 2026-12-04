'''Build a Text Analyzer – Version 1

Create a Python program that analyzes a sentence entered by the user.


Requirements:
1. Accept a sentence.
2. Count total characters.
3. Count words.
4. Count vowels.
5. Count consonants.
6. Display the sentence in uppercase.
7. Display the reversed sentence.'''





text = input("Enter sentence: ")

vowels = "aeiou"
vowel_count = 0
consonant_count = 0

for ch in text.lower():
    if ch in vowels:
        vowel_count += 1
    elif ch.isalpha():
        consonant_count += 1

words = text.split()

print("\n--- Text Analysis ---")
print("Characters:", len(text))
print("Words:", len(words))
print("Vowels:", vowel_count)
print("Consonants:", consonant_count)
print("Uppercase:", text.upper())
print("Reverse:", text[::-1])