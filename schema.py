from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# POST: frontend থেকে যে ডেটা আসে
class StudentCreate(BaseModel):
    name: str = Field(max_length=100)
    age: int = Field(ge=18, le=30)
    email: EmailStr = Field(max_length=150)
    roll: int
    session: str = Field(max_length=20)
    english_score: int = Field(ge=0, le=100)
    math_score: int = Field(ge=0, le=100)
    history_score: int = Field(ge=0, le=100)


# PATCH: শুধু এই field-গুলো বদলানো যায়
class StudentUpdate(BaseModel):
    name: Optional[str] = Field(default=None, max_length=100)
    email: Optional[EmailStr] = Field(default=None, max_length=150)
    english_score: Optional[int] = Field(default=None, ge=0, le=100)
    math_score: Optional[int] = Field(default=None, ge=0, le=100)
    history_score: Optional[int] = Field(default=None, ge=0, le=100)


# Frontend-কে যে ডেটা ফেরত যায়
class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    roll: int
    name: str
    age: int
    email: str
    session: str
    english_score: int
    math_score: int
    history_score: int
    # এই দুটো database-এ থাকে না, service হিসাব করে বসায়
    average: float = 0
    comment: str = ""
