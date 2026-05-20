'''sentence = "Take This Sentence and Convert it to Lowercase."
lowercase_sentence = sentence.lower()

print(lowercase_sentence)



sentence = input("Enter a sentence: ")

# Capitalize the first letter and keep the rest as is
capitalized_sentence = sentence[0].upper() + sentence[1:]

# Print the result
print(capitalized_sentence)


name = "Alice"
age = 25
print("Hi, my name is {} and I am {} years old.".format(name, age))


word = "Potatoes"
char = "a"
# Find first occurrence
index = word.find(char) # Returns 3
# Find all occurrences
all_indices = [i for i, letter in enumerate(word) if letter == char] # Returns [3]



sentence = "The quick brown fox jumps over the lazy dog."
position = sentence.find("fox")
print(position)  # Output: 16

# A string containing tab characters (\t)
text = "Name\tAge\tCity"

# 1. Print the original string with tab characters
print("Original:")
print(text)

# 2. Use expandtabs() with the default size (8 spaces)
print("\nDefault (8 spaces):")
print(text.expandtabs())

# 3. Use expandtabs() with a custom size (4 spaces)
print("\nCustom (4 spaces):")
print(text.expandtabs(4))



my_string = "Hello, World!"
# Encodes the string into UTF-8 bytes
encoded_bytes = my_string.encode('utf-8')
print(encoded_bytes) # Output: b'Hello, World!'



text = "12345"
print(text.isdigit())  # Output: True

mixed_text = "123a5"
print(mixed_text.isdigit())  # Output: False

text = "12345"
print(text.isnumeric()) # Output: True

text = "Python312"
print(text.isalnum())  # Output: True
'''


