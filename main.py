from fastapi import FastAPI, Query
from typing import List, Optional, Dict, Any

app = FastAPI(
    title="Course Management API",
    description="API để quản lý danh sách khóa học, bao gồm xem, lọc và xem chi tiết khóa học."
)

courses: List[Dict[str, Any]] = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses", summary="Lấy danh sách tất cả khóa học")
async def get_all_courses():
    """
    Trả về toàn bộ danh sách các khóa học hiện có.
    """
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search", summary="Lọc khóa học theo hình thức hoặc nhóm")
async def search_courses(
    mode: Optional[str] = Query(None, description="Lọc theo hình thức học: online/offline"),
    category: Optional[str] = Query(None, description="Lọc theo nhóm khóa học: backend/frontend")
):
    """
    Tìm kiếm và lọc các khóa học dựa trên hình thức học (mode) và/hoặc nhóm khóa học (category).
    Nếu không có tham số nào được truyền, trả về toàn bộ danh sách khóa học.
    """
    filtered_courses = courses

    if mode:
        filtered_courses = [course for course in filtered_courses if course["mode"].lower() == mode.lower()]
    
    if category:
        filtered_courses = [course for course in filtered_courses if course["category"].lower() == category.lower()]
    
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": filtered_courses
    }

@app.get("/courses/{course_id}", summary="Lấy chi tiết một khóa học theo ID")
async def get_course_detail(course_id: int):
    """
    Trả về thông tin chi tiết của một khóa học dựa trên ID.
    Nếu khóa học không tồn tại, sẽ trả về thông báo lỗi.
    """
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    
    # If no course found, return the specified message
    return {
        "message": "Không tìm thấy khóa học"
    }
