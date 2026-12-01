from itertools import count
from threading import Lock
from typing import Annotated, TypedDict

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, FiniteFloat

from common import HOST, HTTP_PORT

app = FastAPI(title="Student API")


class Student(TypedDict):
    id: int
    name: str
    score: float


class StudentCreate(BaseModel):
    name: str
    score: FiniteFloat


class StudentUpdate(BaseModel):
    name: str | None = None
    score: FiniteFloat | None = None


students: dict[int, Student] = {
    1: {"id": 1, "name": "Alice", "score": 9.0},
    2: {"id": 2, "name": "Bob", "score": 7.5},
    42: {"id": 42, "name": "Alice", "score": 9.0},
    3: {"id": 3, "name": "Bill", "score": 10.0},
}
student_ids = count(max(students) + 1)
# Uvicorn can serve overlapping requests to synchronous FastAPI handlers.
students_lock = Lock()


@app.get("/students", response_model=None)
def list_students(
    min_score: FiniteFloat = 0,
    limit: Annotated[int, Query(ge=0)] = 20,
) -> list[Student]:
    with students_lock:
        return [
            student for student in students.values() if student["score"] >= min_score
        ][:limit]


def find_student(student_id: int) -> Student:
    student = students.get(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.get("/students/{student_id}", response_model=None)
def get_student(student_id: int) -> Student:
    with students_lock:
        return find_student(student_id)


@app.post("/students", status_code=201, response_model=None)
def create_student(data: StudentCreate) -> Student:
    with students_lock:
        student_id = next(student_ids)
        student: Student = {"id": student_id, "name": data.name, "score": data.score}
        students[student_id] = student
        return student


@app.patch("/students/{student_id}", response_model=None)
def update_student(student_id: int, data: StudentUpdate) -> Student:
    with students_lock:
        student = find_student(student_id).copy()
        if data.name is not None:
            student["name"] = data.name
        if data.score is not None:
            student["score"] = data.score
        students[student_id] = student
        return student


@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int) -> Response:
    with students_lock:
        find_student(student_id)
        del students[student_id]
    return Response(status_code=204)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=HOST, port=HTTP_PORT)
