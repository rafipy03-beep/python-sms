from repository.student_repository import StudentRepository
from schema import StudentCreate, StudentResponse,StudentUpdate
from model.students import Student



class StudentService:
    def __init__(self):
        self.repository=StudentRepository()

    def get_students(self):
        students=self.repository.get_student()
        response_list=[]
        for student in students:
            response_list.append(StudentResponse.model_validate(student))
        return response_list
    
    def add_student(self, student_create:StudentCreate):
        model = Student(**student_create.model_dump())
        db_object= self.repository.add_student(model)
        return db_object

    def update_student(self,roll:str, student_update:StudentUpdate):
        date=student_update.model_dump(exclude_unset=True,exclude_none=True)
        db_object=self.repository.update_student(roll,date)
        return StudentResponse.model_validate(db_object)
