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
# GET/users/1
@app.get("{/users/user_id}")
def get_user_hander(user_id: int):
    return users[user_id-1]

#GET /users/1
