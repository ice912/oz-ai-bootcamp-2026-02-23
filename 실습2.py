from fastapi import FastAPI

app = FastAPI()

#HTTP 요청
# 게시물을 생성하고 싶다
# HTTP Method: 행위
# URL :  대상
# GET /users
# DELETE /comments/1
@app.get("/hello")
def root_handler():
    return hello_world()
    #AI 추론

    def root_handler():
        return{"ping":"pong"}