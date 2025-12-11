from fastapi import FastAPI , Body
# get
app= FastAPI()

# ilk aşamada kolayca öğrenemk için fake db olusturuyouz
courses_db =[
    {'id':1,'instructor':'atil','title':'python','category':'development'},
    {'id':2,'instructor':'ahmet','title':'java','category':'development'},
    {'id':3,'instructor':'atil','title':'jenkins','category':'devops'},
    {'id':4,'instructor':'zeynep','title':'kubernetes','category':'devops'},
    {'id':5,'instructor':'fatma','title':'machine learning','category':'AI'},
    {'id':6,'instructor':'atlas','title':'deep learning','category':'AI'},
]

@app.get("/hello")
async def hello_world():
    return {"message" : "hello world"} # anahtarı message anlamı hello world

@app.get("/courses")
async def get_all_courses(): # butun kursları bıze getırsın
    return courses_db # butun db yı dondur

# linkin sonuna /courses veya /hello de ki neyı acacaıgını bilsin
# /docs nerder hanı hello ve courses varya hangısını calıstırıcagını sorar

#tum kursları degıl aradan bazılarını gormek ıstersek path ve query kullanılır

# PATH parametreleri

@app.get("/courses/{course_title}") # path yanı patıkamıza butun bu courses tıtleyazan yerlere bakcak ve bızım ıstedıgımızı getırcek
async def get_courses(course_title : str): # temız kod yazımı acısından strıngoldugunu belırtıtyoruz
    for course in courses_db : # yukardakı her bır sozlugu ele alsın
        if course.get('title').upper() == course_title.upper(): # anahtarımız tıtle ya bızım 2 satır ustte aldıgımız course_titleye esitse
            return course # o kurs dondurcek


# .upper() buyuk kucuk harfe takılmasın dıye 2 sınıde buyuk harf yapar

# az oncekı actıgımız sayfayı yenılıyoruz ve bu app de eklenıyor ama orda execute diyemıyoruz hemen , bızden parametre ıstıyor db de tıtle de araması gereken parametreyı
# veya url nın yanına /courses/python dersek de ıstedıgımız gelir

#patıkaların çakışmasıdır bu ve usttekı olan çalısıyor
# @app.get("/courses/{course_id}") # bu claısmıyor usttekı gıbı oldugu ıcın 2 sı aynı gıbı dusunuluyro sıstem tarafından
# bu slaşlı yazmıs oldugumuz yola path yanı patıka denir
@app.get("/courses/byid/{course_id}") # 3 / oldu ya çakışmayacak
async def get_courses_by_id(course_id: int):
    for course in courses_db :
        if course.get('id')== course_id:
            return course

#QUERY kullanarak
@app.get("/courses/") # burda patıkaya bısey yazmadıksadece bır / koyduk
async def get_category_by_query(category : str):
    courses_to_return = [] # bos bir dizi oluşturuyoruz
    for course in courses_db:
        if course.get('category').casefold() == category.casefold():
            courses_to_return.append(course) # buraya ekleıyoruz
    return courses_to_return

# mesela tarayıcıdakı url ye ;
# 127.0.0.1:8000/course?category=development dıye de aratabılir

# PATH ve QUERY aynı anda
# 2li flıterleme yapalım bırı path bırı query olsun

@app.get("/course/{course_instructor}/")
async def get_intructor_category_by_query(course_instructor : str , category : str): # 2 parametre ıstıycez
    courses_to_return= [] # bos bır dızı olusturuyoruz
    for course in courses_db:
        if (course.get('instructor').casefold() == course_instructor.casefold()
                and course.get('category').casefold() == category.casefold()):
            courses_to_return.append(course)
    return courses_to_return

# crate (yenı olusturcaz)

@app.post("/courses/create_course")
async def create_course(new_course = Body()): # body gelen ıstedgın govdesındkeı verıyı otomatık new_course degıksenıne alır
    courses_db.append(new_course)

# put (guncelleme)

@app.put("/courses/update_course")
async def update_course(updated_course=Body()):
    for index in range(len(courses_db)):
        if courses_db[index].get("id") == updated_course.get("id"):
            courses_db[index] = updated_course.get("id")
# execute demeden once ilğili sozluktakı bir degerı degıstır , guncellemiş olalım
# ' ile yazmıstık sozluge ama kabul etmıyor " ile yaz

# delete

@app.delete("/courses/delete_course/{course_id}") # course_id yi burda path olarak ısterız
async def delete_course(course_id : int): # burda keısnılke ıd şstenmelı yoksa herseyı sılebılrıız
    for index in range(len(courses_db)):
        if courses_db[index].get("id") == course_id:
            courses_db.pop(index) # pop et bu ındexdekını yanı sıl
            break