from fastapi import FastAPI, Response, status, HTTPException
from schemas.roast import Roast

app = FastAPI()

my_posts = [{"title": "white chocolate mocha", "content": "very good in SB", "rating": 5, "id": 1}, 
            {"title": "blueberry soda", "content": "refreshing @ hermano", "rating": 4, "id": 2}]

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
def get_post(id: int, response: Response):
    post = find_posts(id)

    if not post:
        raise HTTPException(status_code=404, detail=f"post with id: {id} not found")
    return {"data": post}

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def post_feed(roast: Roast):
    roast_dict = roast.model_dump()
    roast_dict["id"] = len(my_posts) + 1
    my_posts.append(roast_dict)
    return {"data": roast_dict}

@app.put("/posts/{id}")
def put_post(id: int):
    pass
    

@app.delete("/posts/{id}")
def delete_post(id: int):
    pass


