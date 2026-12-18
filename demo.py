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
### for loops with lists
count=0
long_words = []
for word in words:
    #print(word)
    if(len(word)>4):
        count+=1
        long_words.append(word)
        print(f"{word}: {len(word)}")
    ##print(f"{word}: {len(word)}")
print(f"Number of words with more than 4 characters: {count}")
print(f"Long words: {long_words}")  
print(len(long_words))

###Dictionaries
testStr = "Hello AI Hello Engineer AI Hello"
words = testStr.lower().split()
dict = {}
for word in words:
    dict[word] = dict.get(word,0) + 1
print(dict)
print(dict.get("test","Not Found"))
print(dict.keys())
print(dict.pop("Hello","Not Found"))
dict.copy()
print(dict)
for word, count in dict.items():
    if(count>1):
        print(f"{word}: {count}")

def count_words(text):
    words = text.lower().split()
    dict = {}
    for word in words: 
        dict[word] = dict.get(word,0) + 1
    return dict

##print(count_words("AI is fun and AI is useful"))
input_text = input("Enter a sentence: ")
for word, count in count_words(input_text).items():
    print(f"{word}: {count}")
print(count_words(input_text))

def count_words_1(text):
    words = text.lower().split()
    counts = {}
    for word in words: 
        word = word.strip(",!")
        if word: 
            counts[word] = counts.get(word,0) + 1
    return counts 

##print(count_words_1("Hello, hello!"))
input_text = input("Enter a sentence:")
for word, count in count_words_1(input_text).items():
    print(f"{word}: {count}")
##puzzle ..print the most frequent word
input_text = input("Enter a sentence")
most_frequent = ""
highest_count = 0 
counts = count_words_1(input_text).items()
for word, count in counts:
    if(count >= highest_count):
        most_frequent = word 
        highest_count = count 
if counts:
    tied_words = []
    for word,count in counts:
        if(count == highest_count):
            tied_words.append(word)
    
    print(f"Most frequent words: {', '.join(tied_words)} ({highest_count})")     
else:
    print("No words entered")   

### Tie handling logic..
def find_most_frequent(counts):
    tied_words = []
    highest_count = 0
    for word,count in counts.items():
        if(count > highest_count):
            highest_count = count
            tied_words = [word]
        else:
            highest_count = count 
            tied_words.append(word)

    return tied_words, highest_count
input_text = input("Enter an input: ")
counts = count_words_1(input_text) ##returns the dictionary..
if counts: 
    ##tied_words, highest_count = find_most_frequent(counts)
    ##print(find_most_frequent(counts))s
    tied_words, highest_count = find_most_frequent(counts)
    if(len(tied_words)==1):
        print(f"Most frequent word: {', '.join(tied_words)} ({highest_count})")
    else:
        print(f"Most frequent words: {', '.join(tied_words)} ({highest_count})")
else:
    print("No words entered")

