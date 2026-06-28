from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# 1. Sửa "/student" -> "/students": Tránh lỗi 404 và đúng chuẩn RESTful cho danh sách
@app.get("/students")
def get_all_students(): # 2. Tên hàm rõ nghĩa hơn cho hành động lấy "tất cả"
    """
    PHÂN TÍCH LỖI CŨ:
    - Endpoint "/student": Sai yêu cầu khách hàng, gây lỗi 404 khi gọi /students.
    - return students[0]: Chỉ trả về 1 object đầu tiên thay vì toàn bộ danh sách.
    """
    
    # 3. Trả về toàn bộ biến 'students' để lấy đầy đủ danh sách sinh viên
    return students