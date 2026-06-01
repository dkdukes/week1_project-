print ("*" *67)

print ("A simple 10 multiple choice questions on basic Python Programming!")

print ("*" *67)

count = 0
row=0
col=0
valid_choices = ["A","B","C","D"]

questions = ["Which of the following is the correct way to print 'Hello World' in Python?",
             "Which symbol is used to assign a value to a variable in Python?",
             "What is the output of the following code? x = 5 y = 2 print(x + y)",
             "Which data type is used to store text in Python?",
             "What is the output of the following code? print(type(3.14))",
             "Which keyword is used to create a function in Python?",
             "What is the output of the following code? for i in range(3): print(i)",
             "Which of the following is a Python list? ",
             "What is the result of the following expression? 10 // 3",
             "Which statement is used to make decisions in Python?"
             ]

answers=[["A. echo('Hello World')", 'B. print("Hello World")','C. printf("Hello World")','D. display("Hello World")'],
         ["A. ==", 'B. :=','C. =','D. =>'],
         ['"A. 52","B. 7","C. 10","D. Error"'],
         ["'A. int','B. float','C. str','D. bool'"],
         ['"A. <class int>","B. <class float>","C. <class str>","D. <class double>"'],
         ["'A. function','B. define','C. func','D. def'"],
         ["'A. 1 2 3','B. 0 1 2','C. 0 1 2 3','D. Error'"],
         ["'A. {1, 2, 3}','B. (1, 2, 3)','C. [1, 2, 3]','D. <1, 2, 3>'"],
         ["'A. 3.33','B. 4','C. 3','D. 1'"],
         ["'A. switch','B. if','C. case','D. select'"]


         ]

correct_answers= ["B","C","B","C","B","D","B","C","C","B"]
print ("Answer the questions below to the best of your knowledge!")

for question in questions:
    print (question)
    for answer in answers[col]:
        print (answer)
    user_answer = input("Your answer: ").strip().upper()
    try:
        if user_answer not in valid_choices:
            print ("Pick a choice from the multiple choices only!")
            break
        # for correct in correct_answers [row]:
        if (user_answer == correct_answers[row]):
            print ("\nCorrect!\n")
            count +=1
        else:
            print("\nWrong answer!\n")
        row +=1
    
    
        # col +=1
    except ValueError as error:
        print(f"Error:Please pick the right choice from the multiple choices!\n")

print ("*" * 10)
print ("Results:")
print ("*" * 10)
print("")
if (count>7):
    print("Your Score is:",count)
    print ("Excellent!")
elif (count>=7 and count>4):
    print("Your Score is:",count)
    print ("Good!")
else:
    print("Your Score is:",count)
    print("Try Again")

