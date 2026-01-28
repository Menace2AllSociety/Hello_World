import score_analyzer_function_huber

studentNum=int(input("Please insert the amount of students you want add"))

for i in range (studentNum):
    name = input("What is the name?")
    grade = int(input("What is the grade?"))
    letter = score_analyzer_function_huber.score_Analyzer(grade)
    print(score_analyzer_function_huber.second_Function(name, grade, letter))