from gitdb.fun import chunk_size
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
class Student(object):
    def __init__(self, name, marks, grades):
        self.name = name
        self.marks = marks
        self.grades = grades

    def details(self):
        return self.name, self.marks, self.grades


    def is_passed(self):
        return self.marks > 60


student = Student("shahid", 90,'A')
student.details()

if student.is_passed():
    print("Passed")
else:
    print("Failed")
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language='python',
    chunk_size=300,
    chunk_overlap=0
)

chunks = splitter.split_text(text)
print(chunks)
print(len(chunks))
