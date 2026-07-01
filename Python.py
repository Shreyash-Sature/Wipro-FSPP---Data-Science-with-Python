"""
Q1)Swapping two numbers without using 3rd variable"""
def Q01():
    a = 10
    b = 20

    a = a + b
    b = a - b
    a = a - b

    print("a =", a)
    print("b =", b)
#Q01()



"""
Q2)Calculate simple interest """
def Q02():
    amount = float(input("Enter principal amount : "))
    interest = float(input("Enter rate of interest  : "))
    years = float(input("Enter number of years  : "))


    si_interest = (amount * interest * years)/100
    print(f"Simple interest on {amount} at r.o.e {interest} in {years} years is {si_interest} ")
#Q02()



"""
Q3)Convert degree into farehneite"""
def degToCels():
    celsius = float(input("Enter temperature in Celsius: "))

    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Fahrenheit:", fahrenheit) 

#degToCels()  


"""
Q4)Accept the number and tell wether ity is even or odd"""
def evenOdd():
    num = float(input("Enter the number to check wether it is even or odd :"))
    if (num % 2 == 0):
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

#evenOdd()


"""
Q5)Accept marks of 5 subjects and calculate total % grade 
garde criteria if 
marks >=90 : A
>=75 : B
>=60 : C
<40 : Fail """

def studExamRecord():
    Sub_marks ={}
    tot_marks=0
    for subjects in range(5):
        Sub_marks[subjects] = float(input(f"Enter marks of Subject {subjects + 1} : "))
        tot_marks += Sub_marks[subjects]

    s1_percent = (tot_marks/500) * 100

    if(s1_percent >= 90):
        print("Student got A grade.")
    elif(s1_percent >= 75 ):
        print("Student got B grade.")
    elif(s1_percent >= 60 ):
        print("Student got C grade.")
    elif(s1_percent >=40):
        print("Student got D grade.")
    elif(s1_percent <= 40):
        print("Student Failed the exam")

#studExamRecord()


"""
Q6)Take Input of 10 numbers and calculate min and max numbers from list"""
def Q6():
    list1 = []
    for i in range (10):
        list1.append(int(input(f"Enter number{i+1} : ")))
    print(min(list1))
    print(max(list1))
#Q6()


""" 
Q7)accept list of integers and remove duplicates using set"""
def w7():
    list =[]
    set = ()
    for i in range(4):
        list.append(int(input("Enter number")))
        set.add(list[i])




"""
Q8)write a program to count the number of odd and even numbers in list"""
def w8():
    list = [1,32,41,11,23,89]
    even_counter = 0
    odd_counter = 0

    for i in list:
        if(i%2 ==0):
            even_counter= even_counter+1
        else:
            odd_counter = odd_counter+1

    print(f"Even Numbers are {even_counter}")
    print(f"Odd Numbers are {odd_counter}")
#w8()


"""
Q9)Create a tuple of 5 subjects display total subjects, 1st sub, last sub"""
def w9():
    tup = ("English", "Hindi", "Maths", "Bio", "Geography")
    print(tup[0], tup[4])
#w9()



"""
Q10)Write a programm to count how many times an element appears in a tuple"""
def w10():
    tup1= (11, 12, 'a', 10, 11, 'vb','1',10)
    print(tup1.count(11))
#w10()

"""
Q11)Creat 2 sets and perform union , intersection difference"""
def w11():
    set1 = {11, 23 , 43, 65, 21, 67, 87, 46}
    set2 = {11, 32, 43, 21, 67, 87}
    union = set1.union(set2)
    intersection = set1.intersection(set2)
    difference = set1- set2
    print("Difference", difference )
    print(f"Union of set {union}")
    print(f"intersection of set {intersection}")
#w11()

"""
Q12)Create a dictionary containing student details and display all keys and values"""
def w12():
    student = {
        "Roll no " : 21,
        "Name " : "Shreyash Sature",
        "Addresss" : "Pandharpur"
    }
    print(student.keys())
    print(student.values())
    print(student.items())
#w12()



"""Accept the sentence from the user and count the frequecy of each word using the dictionary"""
def w13():
    sentence = str(input("Enter a sentence : "))

    words = sentence.split()
    frequency = {}
    for word in words:
        if word in frequency:
            frequency[word] +=1
        else:
            frequency[word] =1
    print (frequency.items())
w13()



    

