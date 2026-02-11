def getGradePoint(courseLetterGrade):
    if (courseLetterGrade == "A"):
        return 4.0;
    elif (courseLetterGrade == "A-"):
        return 3.67;
    elif (courseLetterGrade == "B+"):
        return 3.33;
    elif (courseLetterGrade == "B"):
        return 3.0;
    elif (courseLetterGrade == "B-"):
        return 2.67;
    elif (courseLetterGrade == "C+"):
        return 2.33;
    elif (courseLetterGrade == "C"):
        return 2.0;
    elif (courseLetterGrade == "D"):
        return 1.0;
    else:
        return 0.0;
  
# Main area of code - Code that allows the user to input the variables and then calls to the getGradePoint function
def run():  
    courseLetterGrade = str(input("Enter your course 1 letter grade: "))
    courseCredit = float(input("Enter your course 1 credit: "))
    print(f"Grade point for course 1 is {getGradePoint(courseLetterGrade)}.")
  
    courseLetterGrade2 = str(input("Enter your course 2 letter grade: "))
    courseCredit2 = float(input("Enter your course 2 credit: "))
    print(f"Grade point for course 2 is {getGradePoint(courseLetterGrade2)}.") 
  
    courseLetterGrade3 = str(input("Enter your course 3 letter grade: "))
    courseCredit3 = float(input("Enter your course 3 credit: "))
    print(f"Grade point for course 3 is {getGradePoint(courseLetterGrade3)}.")

    GPA = ((getGradePoint(courseLetterGrade) * courseCredit) + (getGradePoint(courseLetterGrade2) * courseCredit2) + (getGradePoint(courseLetterGrade3) * courseCredit3)) / (courseCredit + courseCredit2 + courseCredit3)

    print(f"Your GPA is: {str(GPA)}")


run()

def sqrt(x):
    if not isinstance(x, (int, float)):
        raise TypeError( 'x must be numeric' )
    elif x < 0:
        raise ValueError( 'x cannot be negative' )