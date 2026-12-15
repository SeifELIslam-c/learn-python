# Read the first text
text = input("Type what you want (end = quit): ")
# While the text is not "end": print it and read the next one
while text != "end":
    print("you typed: ",text)
    text = input("Type some text (end = quit): ")
print("Goodbye!") 