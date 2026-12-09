from database import SessionLocal
from model.students import Student

class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def get_student(self):
        return self.connection.query(Student).all()
    
    def add_student(self,student:Student):
        self.connection.add(student)
        self.connection.flush()
        self.connection.commit()
        self.connection.refresh(student)
        return student



    # def delete_student(self,student:Student):
    #     return self.connection.query(Student)

    def update_student(self, roll:str, data:dict):
        student=self.connection.query(Student).filter(Student.roll==roll).first()
        if student is None:
            return Student
        for key , value in data.items():
            setattr(student,key,value)
        self.connection.commit()
        self.connection.refresh(student)
        return student