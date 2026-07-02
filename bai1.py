from fastapi import FastAPI,Path,HTTPException
from pydantic import BaseModel,Field
from typing import Annotated,Optional

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CourseSchema(BaseModel):
    code: Annotated[str, Field(...,min_length=5)]
    name: Annotated[str, Field(...,min_length=5)]
    duration: Annotated[int, Field(gt=0)]
    fee: Annotated[int, Field(gt=0)]


app = FastAPI()

@app.get("/courses")
def get_courses(keyword: Optional[str] = None,min_fee: Optional[int] = None, max_fee: Optional[int] = None):
    result = courses
    if keyword:
        result = [
            c for c in result
            if keyword.strip().lower() in c['name'].lower()
            or keyword.strip().lower() in c['code'].lower()
        ]

    if min_fee is not None:
        result = [c for c in result if c['fee'] >= min_fee]

    if max_fee is not None:
        result = [c for c in result if c['fee'] <= max_fee]

    return result


@app.get("/courses/{course_id}")
def get_course_detail(course_id: Annotated[int,Path(gt=0)]):
    course = next((c for c in courses if c["id"] == course_id), None)

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return {
        "messages": "Đã tìm thấy thông tin khoá học",
        "data": course
    }

@app.post("/courses")
def create_course(course: CourseSchema):
    new_id = max((c['id'] for c in courses),default=0)+1
    new_course = {
        "id": new_id,
        **course.model_dump()
    }
    courses.append(new_course)

    return {
        "message": "Thêm thành công!",
        "data": new_course
    }


@app.put("/courses/{course_id}")
def update_course_detail(course_id: Annotated[int,Path(gt=0)], course_update: CourseSchema):
    course = next((c for c in courses if c["id"] == course_id), None)

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    course.update(course_update.model_dump())

    return {
        "message": "Cập nhật thành công!",
        "data": course
    }

@app.delete("/courses/{course_id}")
def update_course_detail(course_id: Annotated[int,Path(gt=0)]):
    course = next((c for c in courses if c["id"] == course_id), None)

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )


    courses.remove(course)

    return {
        "message": "Xoá thành công!"
    }