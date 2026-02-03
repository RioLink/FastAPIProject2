from fastapi import FastAPI, Query
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

app = FastAPI()


# Task 1


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    age: int = Field(ge=14)
    is_active: bool = True


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    age: int
    is_active: bool


@app.post("/users/register", response_model=UserResponse)
def register_user(user: UserCreate):

    new_user = {
        "id": 1,
        "email": user.email,
        "age": user.age,
        "is_active": user.is_active
    }
    return new_user


# Task 2

@app.get("/products")
def get_products(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None, min_length=3)
):
    return {
        "page": page,
        "limit": limit,
        "items": []
    }


# Task 3


class FeedbackCreate(BaseModel):
    name: str = Field(min_length=2)
    email: EmailStr
    rating: int = Field(ge=1, le=5)
    comment: Optional[str] = Field(default=None, max_length=200)


class FeedbackResponse(FeedbackCreate):
    message: str


@app.post("/feedback", response_model=FeedbackResponse)
def create_feedback(feedback: FeedbackCreate):
    return {
        **feedback.dict(),
        "message": "Thank you for your feedback!"
    }
