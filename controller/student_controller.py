from fastapi import APIRouter, status

from schema import StudentCreate, StudentUpdate
from service.student_service import StudentService

router = APIRouter(prefix="/students", tags=["students"])


@router.post("", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.save_student(student)


@router.get("", status_code=status.HTTP_200_OK)
def get_all_students():
    service = StudentService()
    return service.get_all_students()


@router.get("/{roll}", status_code=status.HTTP_200_OK)
def get_student(roll: int):
    service = StudentService()
    return service.get_student(roll)


@router.patch("/{roll}", status_code=status.HTTP_200_OK)
def update_student(roll: int, student: StudentUpdate):
    service = StudentService()
    return service.update_student(roll, student)


@router.delete("/{roll}", status_code=status.HTTP_200_OK)
def delete_student(roll: int):
    service = StudentService()
    return service.delete_student(roll)
