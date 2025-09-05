from fastapi import FastAPI, status, HTTPException,Body,Response
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg
app = FastAPI()

# Post schema
class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    vote: Optional[int] = None


myposts = []  # In-memory storage

# Root endpoint
@app.get("/")
def root():
    return {"message": "Hello, Supriya!"}

# Create new post
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(newpost: Post):
    post_dict = newpost.dict()
    post_dict['id'] = randrange(0, 10000)
    myposts.append(post_dict)
    return {"data": post_dict}

# Get all posts
@app.get("/posts")
def get_posts():
    return {"data": myposts}

# Helper to find post by ID
def find_post(id: int):
    for post in myposts:
        if post['id'] == id:  # fixed type comparison
            return post
    return None

# Get one post by ID
@app.get("/post/{id}")
def get_one_post(id: int,response:Response):
    post = find_post(id)
    if not post:
        response.status_code=404
        return {"msg" : "this id is not there"}
        #raise HTTPException(
        #      status_code=status.HTTP_404_NOT_FOUND,
        #       detail="Post not found"
        #   ) 
     
    return {"post_detail": post}
@app.post("/createpost")
def create(pay:dict=Body(...)):
    print(pay)
    return {"new_post":f"title:{pay['title']}  content:{pay['content']}"}
