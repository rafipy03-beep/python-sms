from fastapi import FastAPI
from model.students import Student
from model.course import Course
from database import Base, engine
from router.student_controller import router
Base.metadata.create_all(bind=engine)
app=FastAPI(title="Student Management")

app.include_router(router)