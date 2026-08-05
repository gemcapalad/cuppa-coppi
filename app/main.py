from fastapi import FastAPI, status, Response, HTTPException
from schemas.roast import Roast # Roasts are posts in Cuppa Coppi

app = FastAPI()

my_posts = {1: {"title": "white chocolate mocha", "content": "very good in SB", "rating": 5},
            2: {"title": "blueberry soda", "content": "refreshing @ hermano", "rating": 4}}

def find_posts(id):
    for p in my_posts:
        if p["id"] == id:
            return p

@app.get("/")
def root():
    return {"message": "welcome to cuppa coppi!"}

@app.get("/posts")
def get_feed():
    return {"data": my_posts}

@app.get("/posts/{id}")
def get_post(id: int):
    if id not in my_posts:
        raise HTTPException(status_code=404, detail=f"post with id: {id} not found")
    return {"data": my_posts[id]}

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def post_feed(roast: Roast):
    my_posts[len(my_posts) + 1] = roast
    return {"data": roast.model_dump()}    

@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    if id not in my_posts:
        raise HTTPException(status_code=404, detail=f"post with id: {id} not found")
    my_posts.pop(id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/posts/{id}")
def put_post(id: int, roast: Roast):
    if id not in my_posts:
        raise HTTPException(status_code=404, detail=f"post with id: {id} not found")
    my_posts[id] = roast
    return {"data": my_posts[id]}


