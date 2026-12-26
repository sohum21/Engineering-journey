sentence = input("Enter a sentence: ")
words = sentence.lower().split()

frequency = {}

for word in words:
    # Remove basic punctuation if needed
    word = word.strip(".,!?")
    frequency[word] = frequency.get(word, 0) + 1

print("\nWord Frequencies:")
for word, count in frequency.items():
    print(f"{word}: {count}")
