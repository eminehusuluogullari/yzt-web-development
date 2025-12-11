from fastapi import FastAPI,Body , Path, Query,HTTPException
from typing import Optional

from matplotlib.pyplot import title
from pydantic import BaseModel, Field
from starlette import status

from FastCrud import courses_db

app =FastAPI()

class Course:
    id:int
    title:str
    instructor:str
    rating=int
    published_date:int

    def __init__(self,id:int ,title:str, instructor:str,rating:int , published_date:int):
        self.id=id
        self.title=title
        self.instructor=instructor
        self.rating=rating
        self.published_date=published_date

courses_db=[
    Course(id=1, title="python", instructor="atil", rating=5, published_date=2029),
    Course(id=2, title="kotlin", instructor="ahmet", rating=5, published_date=2026),
    Course(id=3, title="jenkins", instructor="atil", rating=5, published_date=2023),
    Course(id=4, title="kubernetes", instructor="zeynep", rating=2, published_date=2030),
    Course(id=5, title="machine learning", instructor="fatma", rating=1, published_date=2036),
    Course(id=6, title="deep learning", instructor="atlas", rating=3, published_date=2039),
]

# bu http odunu hkafamıza gore yazabılırız ama sonuc alırken sıkıntı yaratabılır
@app.get("/courses",status_code= status.HTTP_200_OK) # işlem basrılıı olursa 200 ok don demek bu
async def get_all_courses():
    return courses_db

# filretelemme yapalım path ıle
@app.get("/courses/{course_id}", status_code=status.HTTP_200_OK)
async def get_course(course_id: int = Path(gt=0)):
    for course in courses_db:
        if course.id == course_id:
            return course
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail ="course not found")

# query ile filtreleme işlemi

@app.get("/courses/", status_code=status.HTTP_200_OK) # sonuna sadece slaş koyduk cunku fıltermız olacak sey buraya gelecek
async def get_courses_by_rating(course_rating: int = Query(gt=0 ,lt=6)):
    courses_to_return = []# bir reytıngde bırden fazla course olabılecegı ıcin
    for course in courses_db:
        if course.rating == course_rating:
            courses_to_return.append(course)
        return courses_to_return

 















