# display grade using dictionaries
student_marks={
    "james":95,
    "harry":85,
    "jimmy":56,
    "Rahul":41,
    "anki":98,
    "prem":34
}
student_grade={}
for student in student_marks:
    marks=student_marks[student]
    if marks>92:
        student_grade[student]="A+"
    elif marks>82:
        student_grade[student]="A"
    elif marks>72:
        student_grade[student]="B+"
    elif marks>62:
        student_grade[student]="B"
    elif marks>52:
        student_grade[student]="C"
    elif  marks>42:
        student_grade[student]="D"
    else:
        student_grade[student]="F"
print(student_grade)