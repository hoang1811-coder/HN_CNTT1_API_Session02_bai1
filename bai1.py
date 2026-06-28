
"""
1. Phân tích lỗi:

- API trả về dữ liệu dạng String nên Frontend không đọc được JSON
- Sử dụng nối chuỗi (hoặc str()) để trả dữ liệu là không cần thiết

2. Nguyên nhân:
- FastAPI tự động chuyển list hoặc dict thành JSON
- HTTP Method GET đã thể hiện hành động lấy dữ liệu nên không cần thêm "get" trong URL

3. Cách sửa:
- Đổi endpoint:
    /getStudents -> /students
- Trả về trực tiếp biến students (list), không dùng str() hoặc nối chuỗi.

4. Kết quả:
- API trả về JSON Array đúng chuẩn.
- Endpoint tuân thủ RESTful API

"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Van B"},
    {"id": 3, "name": "Le Van C"}
]

@app.get("/students")
def get_students():
    return students
