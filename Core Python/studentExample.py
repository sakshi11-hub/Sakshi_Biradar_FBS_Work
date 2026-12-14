
import pickle
class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks

s1 = Student('sakshi',101,90)
s2 = Student('priya',102,75)
s3 = Student('om',103,85)

student = [s1,s2,s3]

for i in range(len(student)):
    for j in range(i+1, len(student)):
        if student[i].marks< student[j].marks:
            student[i],student[j] = student[j],student[i]

try:
    with open('student.txt','wb') as f:
        pickle.dump(student,f)      
    with open('student.txt','rb') as f:
        data= pickle.load(f)

    for s in data:    
        print(s.name,s.marks)

except Exception as e:
    print(e)      

