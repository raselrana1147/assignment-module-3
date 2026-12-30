
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl

app = FastAPI(
    title="Course Management API",
    description="A simple API to manage online courses.",
    version="1.0.0"
)


class Course(BaseModel):
    id: int
    name: str
    instructor: str
    duration: float
    website: HttpUrl


courses = []


@app.get("/")
def root():
    return {"message": "Welcome to Course Management API"}


@app.get("/courses")
def get_courses():
    return {"success": True, "data": courses}


@app.post("/courses", status_code=201)
def create_course(course: Course):
    new_course = {
        "id": len(courses) + 1,
        **course.model_dump(mode="json")
    }

    courses.append(new_course)

    return {
        "success": True,
        "message": "Course created successfully",
        "data": new_course
    }

@app.put("/courses/{course_id}")
def update_course(course_id: int, updated_course: Course):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            updated_data = {
                "id": course_id,
                **updated_course.model_dump(mode="json")
            }

            courses[index] = updated_data

            return {
                "success": True,
                "message": "Course updated successfully message update",
                "data": updated_data
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found in database"
    )


