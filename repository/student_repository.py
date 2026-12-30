from database import SessionLocal
from model import Student



# শুধু database-এর কাজ। "with" শেষ হলে session নিজে থেকেই বন্ধ হয়।
class StudentRepository:
    def add_student(self, student: Student):
        with SessionLocal() as connection:
            connection.add(student)
            connection.commit()
            connection.refresh(student)
            return student

    def all_students(self):
        with SessionLocal() as connection:
            return connection.query(Student).order_by(Student.roll).all()

    def get_student(self, roll: int):
        with SessionLocal() as connection:
            return connection.query(Student).filter(Student.roll == roll).first()

    def update_student(self, roll: int, student_payload: dict):
        with SessionLocal() as connection:
            student = connection.query(Student).filter(Student.roll == roll).first()
            if student is None:
                return None
            for key, value in student_payload.items():
                setattr(student, key, value)
            connection.commit()
            connection.refresh(student)
            return student

    def delete_student(self, roll: int):
        with SessionLocal() as connection:
            student = connection.query(Student).filter(Student.roll == roll).first()
            if student is None:
                return False
            connection.delete(student)
            connection.commit()
            return True
