from fastapi import FastAPI, status, HTTPException,Body,Response
from pydantic import BaseModel
from typing import Optional
from random import randrange
from datetime import datetime
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

class Post(BaseModel):
 
    title: str
    content: str
    published: bool = True
   
try:
    conn=psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='Kharshitha@123',cursor_factory=RealDictCursor,  options="-c search_path=public")
    cursor=conn.cursor()
    print('connection is succesfully created')
except Exception as error:
    print('connecting to database failed')  
    print('Error',error)  
myposts=[]

@app.get("/posts")
def get_posts():
    cursor.execute("""SELECT * FROM posts """)
    allposts=cursor.fetchall()
    print(allposts)
    return {"data":allposts}

# Create new post
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    #cursor.execute
    cursor.execute("""insert into posts(title,content,published) values (%s,%s,%s)  returning *  """,(post.title,post.content,post.published) )
    newpost=cursor.fetchone()
    conn.commit()
    return {"data":newpost}


# Get one post by ID
@app.get("/post/{id}")
def get_one_post(id: int):
    cursor.execute("""select * from posts where id=%s""",str(id))
    post=cursor.fetchone()
    if not post:
        #response.status_code=404
        #return {"msg" : "this id is not there"}
        raise HTTPException(
             status_code=status.HTTP_404_NOT_FOUND,
              detail="Post not found"
           ) 
     
    return {"post_detail": post}
@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int):
    cursor.execute(""" delete from posts where id =%s returning * """,str(id))
    deleted_post=cursor.fetchone()
    conn.commit()
    if deleted_post==None:
        raise HTTPException(
             status_code=status.HTTP_404_NOT_FOUND,
              detail="Post not found"
           ) 
    return Response(status_code=status.HTTP_204_NO_CONTENT)
@app.put("/posts/{id}")
def update_post(id:int,post:Post):
    cursor.execute("""update posts set title = %s ,content = %s,published = %s where id=%s  returning * """,(post.title,post.content,post.published,str(id)))   
    update_post=cursor.fetchone()
    conn.commit()
    if update_post==None:
        raise HTTPException(
             status_code=status.HTTP_404_NOT_FOUND,
              detail="Post not found")
    return {"data":update_post}