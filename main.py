from fastapi import FastAPI
app = FastAPI()
users = [
    {"id":1, "name":"alex"},
    {"id":2, "name":"bob"},
    {"id":3, "name":"chris"},
]
#전체 사용자 조회 API
@app.get("/users")
def get_users_handlers():
    return users

# {user_id}번 사용자 조회 API
# Path + Parameter 동적으로 바뀌는 값을 한 번에 처리
#Path Parameter type hint 명시한 타입에 맞는지 검사와 보장
@app.get("{/users/user_id}")
def get_user_hander(user_id: int):
    return users[user_id-1]



