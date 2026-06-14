from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0,lt=10,description="Return the GPA",default=6)


new_student = {'name': 'Shahid', 'age': 23, 'email': 'abc@gmail.com','cgpa': 3.0,}
student = Student(**new_student)
print(student)