def getgrade(marks):
    if marks >=90:
        return 'A'
    if marks >=80:
        return 'B'
    if marks >=70:
        return 'C'
    if marks >=60:
        return 'D'
    else:
        return 'Fail'
    marks = []
    for i in range(1,6):
        marks = int(input("Enter your marks for {i}:"))
        marks.append(marks)
        average = sum(marks) / len(marks)
        grade = getgrade(average)
    marks=int(input("Enter your marks:"))
    grade=getgrade(marks)
    print(f"your grade: {grade}")