def score_Analyzer(studentGrade):
    if studentGrade>=90:
        return("A")
    elif studentGrade>=80:
        return("B")
    elif studentGrade>=70:
        return("C")
    else:
        return("F")

def second_Function(name, number_grade, letter_grade):
    return [name, number_grade, letter_grade]