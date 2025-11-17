#  A string is a sequence of characters enclosed in single quotes (') or double quotes (").
# Strings are used to store textual data.

# Practice Questions 1
# 1. Print the first and last character of "Programming"..
message = "Programming"
print(message[0])  # p
print(message[-1])  #  g

# 2. Extract the substring "gram" from "Programming" using slicing.

# | Character | P | r | o | g | r | a | m | m | i | n | g  |
# | Index     | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |

print(message[3:7])
# 3. What does message[3:7] mean?

# 3 start at index 3, which is "g"

# 7 stop at index 7 (but do not include index 7 , Python slicing stops one step before)

# 3. Reverse the string "Python" using slicing.
text = "Python"
print(text[::-1])  # "nohtyP"
# |p | y | t | h | o | n  |
# |-6|-5 |-4 |-3 |-2 | -1 |


# Practice Questions 2
# 1. Concatenate "Python" and "Rocks" with a space in between.
message = "python"
print(message + " " + "Rocks") # Python Rocks


# 2. Combine "Data" and "Science" into a single string.
text1 = "Data"
text2 = "Science"
result = text1 + text2
print(result)  # DataScience


# Practice Questions 3
# 1. Print your name and age using f-strings.
name = "Winnie"
age = 21
print(f"My name is {name} and I am {age} years old.")

# 2. Use format() to print "I love Python" with a variable storing "Python".
text = "Python"
print("I love {}".format(text))

# 3. Use % formatting to display "Score: 95%" with a variable score = 95.
score = 95
print("Score: %d%%" % score)
# . Why do we write %%?
# %d is replaced by 95 and no % at the end but %% show 95% on the output/(%% → becomes a single %)
# A single % in Python formatting is special it is used for placeholders (%d, %s, etc.).
# So, to print an actual % symbol, you must do it by writing %%.
# name = "Gorret"
# age = 25
# print("My name is %s and I am %d years old." % (name, age))


# Practice Questions 4
# 1. Convert "python" to "PYTHON".
text = "python"
print(text.upper()) # PYTHON

# 2. Remove extra spaces from " Data Science ".
text = " Data Science "
print(text.strip())

# 3. Replace "Java" with "Python" in "I love Java".
text = "I love Java"
print(text.replace("Java", "Python")) #I love python

# 4. Split "apple,banana,cherry" into a list.
fruits = "apple,banana,cherry"
print(fruits.split(",")) #"apple", "banana", "cherry"

# 5. Join ["Python", "is", "fun"] with spaces to form a sentence.
words = ["Python", "is", "fun"]
print(" ".join(words)) #Python is fun


# Practice Questions5
# 1. Print "Hello" and "Python" on two separate lines.
print("Hello\nWorld")

# 2. Print a path "C:\newfolder\test" correctly using escape characters.
print(r"C:\\newfolder\\test")

# Practice Questions
# 1. Change "Python" to "Pyxhon" by creating a new string.

word = "Python"
new_word = word[:2] + "x" + word[3:]
print(new_word)  # Pyxhon
# |p | y | t | h | o | n |
# |0 | 1 | 2 | 3 | 4 | 5 |


# 2. Try changing a character directly and note the error.
# word = "Python"
# word[2] = "x"
# TypeError: 'str' object does not support item assignment
# Explanation:

# Strings in Python cannot be moved.
# You must always create a new string instead of editing an existing one. just like the  "x" above
