from pydantic import BaseModel # type:ignore
from typing import List
import json

class Lesson(BaseModel):
    lesson_id: int
    topic: str

class Module(BaseModel):
    module_id: int
    name: str
    lessons: List[Lesson]

class Course(BaseModel):
    course_id: int
    title: str
    modules: List[Module]

# Create lessons
lesson1 = Lesson(lesson_id=1, topic="Introduction to Python")
lesson2 = Lesson(lesson_id=2, topic="Data Types")
lesson3 = Lesson(lesson_id=3, topic="Control Flow")
lesson4 = Lesson(lesson_id=4, topic="Functions")
lesson5 = Lesson(lesson_id=5, topic="Modules and Packages")

# Create modules
module1 = Module(module_id=101, name="Python Basics", lessons=[lesson1, lesson2, lesson3])
module2 = Module(module_id=102, name="Intermediate Python", lessons=[lesson4, lesson5])

# Create course
course = Course(course_id=1001, title="Complete Python Course", modules=[module1, module2])

# ✅ Print JSON with indentation (Pydantic v2)
print(course.model_dump_json(indent=4))
