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
#re3()

#find all whitespaces characters in string
def re4():
    text = "  hello world he he"
    wspaces = re.findall(r"\s+", text)
    print(wspaces.length)
#re4()

# display date in dd-mm-yyyy format
def re5():
    text = "todays date is 27-07-2026"
    #text = "Today's date is 27-07-2026"

    match = re.search(r"\b\d{2}-\d{2}-\d{4}\b", text)

    if match:
        print("Date Found")
        print(match.group())
    else:
        print("Date Not Found")
#re5()


#extract valid roll numbers straing with AIDS followed by 3 digits
def re6():
    roll_no = "Roll nos : AIDS001, AIDS002, AIDS018"
    match = re.findall(r"\bAIDS\d{3}\b", roll_no)
    print(match)
#re6()

#check wether the password starts with capital letter followed by 5 digits
def re7():
    password = "Shreyash12345"
    
    if re.fullmatch(r'^[A-Z][A-Za-z0-9]{5,}$', password):
        print("Valid Password")
    else:
        print("Password Invalid!")
re7()

#find repetetive consecutive words
def re8():
    text = "python python is famous programming language"
    repeated_words = re.findall(r"\b(\w+)\s+\1\b",text)
    print(repeated_words)
re8()

#replace multiple spaces in a sentence with a single space
def re9():
    text = "    shreyash   sature   hello"
    formatted_sent = re.sub(r"\s+"," ",text).strip()
    print(formatted_sent)
re9()