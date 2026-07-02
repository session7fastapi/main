from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Manager Student API",
)

# Schema gửi lên khi tạo Student (không cần truyền id)
class StudentRequestDTO(BaseModel):
    username: str
    email: str
    password: str

# Schema thông tin Student trả về (có kèm id)
class StudentResponseDTO(BaseModel):
    id: int
    username: str
    email: str
    password: str

# Schema bọc ngoài cho Response thành công
class StudentCreateResponse(BaseModel):
    status_code: int
    message: str
    data: StudentResponseDTO

student_dtb = [
    {"id": 1, "username": "Binh", "email": "binh@gmail.com", "password": "123"},
    {"id": 2, "username": "Long", "email": "long@gmail.com", "password": "123"},
    {"id": 3, "username": "Hoa", "email": "hoa@gmail.com", "password": "123"},
]

# 1. API Thêm sinh viên (Sử dụng StudentCreateResponse làm response_model)
@app.post("/students", tags=["Students"], response_model=StudentCreateResponse)
def create_student(student: StudentRequestDTO): 
    student_id = len(student_dtb) + 1
    new_student = {
        "id": student_id,
        "username": student.username,
        "email": student.email,
        "password": student.password,
    } 
    student_dtb.append(new_student)   
    return {
        "status_code": 201,
        "message": "Thêm thành công",
        "data": new_student  # map tự động với StudentResponseDTO trong Schema bọc ngoài
    } 

# 2. API Lấy danh sách toàn bộ sinh viên
@app.get("/students", tags=["Students"])
def get_students(): 
    return student_dtb   

# 3. API Lấy chi tiết sinh viên theo ID
@app.get("/students/{student_id}", tags=["Students"])
def get_student(student_id: int): 
    for student in student_dtb:
        if student["id"] == student_id:
            return {
                "status_code": 200,
                "message": "lay sinh vien thanh cong",
                "data": student  
            }
    raise HTTPException(status_code=404, detail="Student not found")
