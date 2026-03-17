print("===== PROGRAM 1: LENGTH OF A STRING =====")
text = input("Enter a string: ")
print("The length of the string is:", len(text))


print("\n===== PROGRAM 2: COUNT CHARACTERS IN A STRING =====")
text2 = input("Enter another string: ")

count = 0
for char in text2:
    count = count + 1

print("Number of characters:", count)

print("\n===== PROGRAM 3: REPLACE FIRST CHARACTER OCCURRENCES =====")
text3 = input("Enter a string: ")

first_char = text3[0]
new_string = first_char + text3[1:].replace(first_char, '$')

print("Result:", new_string)

print("\n===== PROGRAM 4: SWAP FIRST TWO CHARACTERS OF TWO STRINGS =====")
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

new_str1 = str2[:2] + str1[2:]
new_str2 = str1[:2] + str2[2:]

print("Result:", new_str1 + " " + new_str2)

print("\n===== PROGRAM 5: CONCATENATE 4 STRINGS =====")
a = "I"
b = "love"
c = "learning"
d = "Python"

sentence = a + " " + b + " " + c + " " + d
print(sentence)

print("\n===== PROGRAM 6: CONCATENATE TWO USER INPUT STRINGS =====")
first = input("Enter first word: ")
second = input("Enter second word: ")

result = first + " " + second
print("Concatenated string:", result)

print("\n===== PROGRAM 7: NAME AND AGE PARAGRAPH =====")
name = "Pauleen Fiona"
age = 18

paragraph = "My name is " + name + " and I am " + str(age) + " years old. I am currently learning Python programming."

print(paragraph)