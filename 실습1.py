from fastapi import FastAPI

users = [
    {"id":1, "name":"alex"},
    {"id":2, "name":"bob"},
    {"id":3, "name":"chris"},
]
app = FastAPI()

#HTTP 요청
# 게시물을 생성하고 싶다
# HTTP Method: 행위
# URL :  대상
def hello_world():
    return {"msg":"hello_world"}
# GET /users
# DELETE /comments/1
#전체 사용자 조회 API
@app.get("/users")
def get_users_handlers():
    return users
