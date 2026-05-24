
stu_data=[
    {
        "name":"ram", "rollno":20,"age":22,"course":"python"
    },
    {
        "name":"mohan","rollno":22,"age":24,"course":"java"
    }
]


def new_data(name, rollno, age, course):
    new_stu = {}
    new_stu['name']=name
    new_stu['roll_no']=rollno
    new_stu['age']=age
    new_stu['course']=course
    stu_data.append(new_stu)

new_data('shyam',22,20,'c++')
print(stu_data)