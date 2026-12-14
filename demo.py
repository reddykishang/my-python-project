print('my first python')
print (1 ** 2)
print (2 + 3)
print (4 // 3)
print (4 / 3)
print (4 % 3)
print (4 * 3)
check = 'my first python'
print(check.split())
print(dir(check))
check = " Hello, AI Engineer! "
print(check.strip())
print(check.lower().strip())
print(check.split())
print("Hello", end=" ")
print("World")
print(check.startswith("Rama"))
#help(check.strip)
if(check.strip().startswith("Hello")):
    print("yes, you are right")
else:
    print("no, you are wrong")
print(check.strip().index("H"))
print(id(check))
print(hex(id(check)))
### indexing and slicing
print(check.strip()[0])
print(check.strip()[2:])
print(check.strip()[2:10])
print(check.strip()[:4])
print(check.strip()[-1])
### Checking for text in a string
print("He" in "Hello")
print("AI" in check.strip())
print(check.replace(" ", "$$"))
print(check)
### Format strings
name = "Bala"
age = 25    
print(f"My name is {name} and I am {age} years old")
text = "HELLO AI Engineer"
words = text.lower().split()
first_word = words[0]
text_len = len(words)
print(f"First word: {first_word} | Word count: {text_len}")