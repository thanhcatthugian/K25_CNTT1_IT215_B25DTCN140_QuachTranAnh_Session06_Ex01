
from fastapi import FastAPI,HTTPException,status,Path,Query
from pydantic import BaseModel,Field

app = FastAPI()

class Course(BaseModel):
    code:str = Field(...,examples=["PY101"])
    name:str = Field(...,examples=["Python"])
    duration:int = Field(...,gt= 0,examples=["30"])
    fee:int = Field(...,ge=0,examples=["3000000"])

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


@app.post("/courses",tags = ["Them khoa hoc"])

def add_course(add_course:Course):
    for i in courses:
        if add_course.code==i["code"]:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="code không được trùng"
            )
    new_id = courses[-1]["id"]+1 if len(courses)>0 else 1
    add_dict = add_course.model_dump()
    add_dict["id"] = new_id
    courses.append(add_dict)
    raise HTTPException(
        status_code=status.HTTP_201_CREATED,
        detail = "them thanh cong khoa hoc"
    )
@app.get("/courses/show-all",tags=["Hien thi toan bo danh sach"])

def show_all():
    return{
        "messege":"Toan bo danh sach khoa hoc",
        "data": courses
    }


@app.get("/courses/{course_id}",tags = ["Lay thong tin chi tiet 1 khoa hoc thong qua id"])

def show_through_id(course_id:int = Path(...)):
    for i in courses:
        if i["id"]==course_id:
            return{
                "messege": f"Tim thay khoa hoc co id {course_id}",
                "data": i
            }
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "Course not found"
        )

@app.get("/courses",tags=["Tim kiem khoa hoc theo name hoac code cung voi hoc phi nho nhat va lon nhat"])

def show_through_varius_condition(keyword:str =Query(None),min_fee:int = Query(None,ge=0),max_fee:int = Query(None,ge=0)):
    if keyword:
        keyword_list = []
        for i in courses:
            if keyword.lower() in i["code"].lower() or keyword.lower() in i["name"].lower():
                keyword_list.append(i)
        if keyword_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": keyword_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif min_fee:
        min_fee_list = []
        for i in courses:
            if i["fee"]>=min_fee:
                min_fee_list.append(i)
        if min_fee_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": min_fee_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif max_fee:
        max_fee_list = []
        for i in courses:
            if i["fee"]<=max_fee:
                max_fee_list.append(i)
        if max_fee_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": max_fee_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif max_fee and min_fee:
        max_min_list = []
        for i in courses:
            if i["fee"]>=min_fee and i["fee"]<=max_fee:
                max_min_list.append(i)
        if max_min_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": max_min_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif keyword and min_fee:
        key_min_list = []
        for i in courses:
            if keyword.lower() in i["code"].lower() or keyword.lower() in i["name"].lower() and i["fee"]>=min_fee:
                key_min_list.append(i)
        if key_min_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": key_min_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif keyword and max_fee:
        key_max_list = []
        for i in courses:
            if keyword.lower() in i["code"].lower() or keyword.lower() in i["name"].lower() and i["fee"]<=max_fee:
                key_max_list.append(i)
        if key_max_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": key_max_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif keyword and min_fee and max_fee:
        key_max_min_list = []
        for i in courses:
            if keyword.lower() in i["code"].lower() or keyword.lower() in i["name"].lower() and i["fee"]>=min_fee and i["fee"]<=max_fee:
                key_max_min_list.append(i)
        if key_max_min_list:
                return{
                    "messege": "Tim thay khoa hoc",
                    "data": key_max_min_list
                }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail = "Khong tim thay thong tin phu hop"
            )
    elif keyword is None and min_fee is None and max_fee is None:
        return{
                    "messege": "Tim thay khoa hoc",
                    "data": courses
                }
    


@app.put("/courses/{course_id}",tags = ["Cap nhat thong tin khoa hoc thong qua id"])

def update_information(update_course:Course,course_id:int = Path(...)):
    for i in courses:
        if i["id"]==course_id:
            found_information = i
    found_information.update(update_course)
    raise HTTPException(
        status_code=status.HTTP_200_OK,
        detail="da cap nhat thanh cong thong tin"
    )

@app.delete("/courses/{course_id}",tags = ["Xoa khoa hoc theo id"])
def remove_course(course_id:int = Path(...)):
    for i in courses:
        if i["id"]==course_id:
            remove_course = i
    courses.remove(remove_course)
    raise HTTPException(
    status_code=status.HTTP_204_NO_CONTENT,
    detail="da xoa thanh cong thogn tin"
)
