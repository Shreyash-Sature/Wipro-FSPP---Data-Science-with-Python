import re 

def re1():
    text = "Email: shreyash@gmail.com \nEmail: sature@gmail.com"
    match = re.findall(r"\S+@\S+",text)


    if match:
        print("Match Found")
        print(match)
    else:
        print("Match Not found!")

# extract all numbersfrom string using regular expression
def re2():
    text = "Numbers : 23 55 111 13242"
    numbers = re.findall(r"\d+", text)
    print(numbers)

#re2()


#find a word starting with capital letter
def re3():
    text = "My name is Shreyash Sature"
    cap = re.findall(r"\b[A-Z]\w+",text)
    print(cap)
re3()
