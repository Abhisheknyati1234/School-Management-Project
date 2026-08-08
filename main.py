from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Backend.app.api import auth, users, students, teachers, courses, attendance, grades, timetable
from Backend.app.database import Base, engine

app = FastAPI(title = "School Management API")

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the School Management API"}

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])  
app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(teachers.router, prefix="/teachers", tags=["Teachers"])
app.include_router(courses.router, prefix="/courses", tags=["Courses"])
app.include_router(attendance.router, prefix="/attendance", tags=["Attendance"])
app.include_router(grades.router, prefix="/grades", tags=["Grades"]) 
app.include_router(timetable.router, prefix="/timetable", tags=["Timetable"])


  

