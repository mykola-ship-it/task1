words = [
    "apple",
    "banana",
    "apple",
    "orange",
    "banana",
    "kiwi"
]

words_tuple = tuple(words)

unique_words = set(words_tuple)

print("Кортеж слів:")
print(words_tuple)

print("\nУнікальні слова:")
print(unique_words)

print("\nКількість унікальних слів:", len(unique_words))