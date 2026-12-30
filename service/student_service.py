from fastapi import HTTPException, status

from model import Student
from repository.student_repository import StudentRepository
from schema import StudentCreate, StudentResponse, StudentUpdate


# হিসাব ও নিয়মকানুন (average, comment, roll আছে কি না)
class StudentService:
    def __init__(self):
        self.repository = StudentRepository()

    def save_student(self, student_payload: StudentCreate):
        if self.repository.get_student(student_payload.roll):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Roll {student_payload.roll} already exists",
            )
        model = Student(**student_payload.model_dump())
        db_response = self.repository.add_student(model)
        return self.make_response(db_response)

    def get_all_students(self):
        response_list = []
        for student in self.repository.all_students():
            response_list.append(self.make_response(student))
        return response_list

    def get_student(self, roll: int):
        student = self.repository.get_student(roll)
        if student is None:
            raise self.not_found(roll)
        return self.make_response(student)

    def update_student(self, roll: int, student_payload: StudentUpdate):
        payload = student_payload.model_dump(exclude_unset=True, exclude_none=True)
        student = self.repository.update_student(roll, payload)
        if student is None:
            raise self.not_found(roll)
        return self.make_response(student)

    def delete_student(self, roll: int):
        if not self.repository.delete_student(roll):
            raise self.not_found(roll)
        return {"message": f"Student {roll} deleted"}

    # ---------- সাহায্যকারী function ----------
    def make_response(self, student: Student):
        response = StudentResponse.model_validate(student)
        total = student.english_score + student.math_score + student.history_score
        response.average = round(total / 3, 2)
        response.comment = self.comment_for(response.average)
        return response

    def comment_for(self, average: float):
        if average >= 80:
            return "Excellent"
        if average >= 70:
            return "Very Good"
        if average >= 60:
            return "Good"
        return "Need Improvement"

    def not_found(self, roll: int):
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No student found with roll {roll}",
        )
