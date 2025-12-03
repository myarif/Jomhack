#String Manipulation:

# single_qoute = 'Hello'
# double_qoute = "World"
# triple_qoute = """Multi-line string"""

# text = "Python Programming"
# #       0123456789

# print(text[0])      #first character
# print(text[-1])     #last character
# print(text[0:6])    #slice 0 to 5
# print(text[:6])     #from start to 5
# print(text[7:])     #7 to end

# # String Method:

# name = " bob the builder "

# print(len(name))                        #length
# print(name.strip())                     #Remove Whitespace
# print(name.upper())                     #Uppercase
# print(name.lower())                     #Lowercase
# print(name.title())                     #title case
# print(name.replace("bob", "jane"))      #Replace

# #String Formatting:

# name = "John Doe"
# age = 30

# message_1 = f"My name is {name} and I am {age} years old."           #f-strings
# # message_2 = "My name is {} and I am {} years old.".format(name, age) #str.format()
# # message_3 = "My name is %s and I am %d years old." % (name, age)     #%-formatting

# print(message_1)
# print(message_2)
# print(message_3)

#Exercise:

text = """Python is a powerful programming language. It's easy to learn
and versatile!
You can use Python for web development, data science, and
automation. The syntax is clean and readable.
This makes Python perfect for beginners and experts alike.
"""
words = text.split()
words_count = len(words)
print("This Text have:", len(words), "words") 
print("This Text have:", len(text),"characters")
print("This Text have:", text.count('.')+text.count('!'),"sentence")


# Answers from trainer:

# char_count = len(text)
# char_count_no_spaces = len(text.replace(' ', ''))
# word_count = len(text.split())
# sentence_count = text.count('.') + text.count('!') + text.count('?')

# print(f"Character count (including spaces): {char_count}")            # 239
# print(f"Character count (excluding spaces): {char_count_no_spaces}")  # 204
# print(f"Word count: {word_count}")                                    # 38
# print(f"Sentence count: {sentence_count}")                            