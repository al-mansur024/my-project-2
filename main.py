from fastapi import FastAPI, HTTPException
from typing import Optional, List, Dict
from pydantic import BaseModel


app = FastAPI()


class User(BaseModel):
    id: int
    name: str
    age: int


class Author(BaseModel):
    id: int
    full_name: str
    country: str


class Post(BaseModel):
    id: int
    title: str
    year_book: int
    author: Optional[Author] = None


class PostCreate(BaseModel):
    title: str
    year_book: int
    author: Optional[Author] = None


users = [
    {'id': 1, 'name': 'Jony', 'age': 18},
    {'id': 2, 'name': 'Jessica', 'age': 18},
    {'id': 3, 'name': 'Robert', 'age': 18},
    {'id': 4, 'name': 'Almas', 'age': 18},
    {'id': 5, 'name': 'Fidan', 'age': 18}
]

authors = [
    {'id': 1, 'full_name': 'Alexandr Pushkin', 'country': 'Russia'},
    {'id': 2, 'full_name': 'Alexandr Makedonskiy', 'country': 'Russia'},
    {'id': 3, 'full_name': 'Alexandr Zhmyh', 'country': 'Russia'},
    {'id': 4, 'full_name': 'Lev Tolstoy', 'country': 'Russia'},
]

posts = [
    {'id': 1, 'title': 'Book1', 'year_book': 2022, 'author': authors[0]},
    {'id': 2, 'title': 'Book2', 'year_book': 2023, 'author': authors[1]},
    {'id': 3, 'title': 'Book3', 'year_book': 2024, 'author': authors[2]},
    {'id': 4, 'title': 'Book4', 'year_book': 2025, 'author': authors[3]},
]


@app.get("/")
async def library() -> str:
    return "Welcome to library"


@app.get("/books")
async def get_books() -> List[Post]:
    return [Post(**post) for post in posts]


@app.get("/books/{id}")
async def get_book(id: int) -> Post:
    for post in posts:
        if post["id"] == id:
            return Post(**post)
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/search")
async def search(post_id: Optional[int] = None) -> Dict[str, Optional[Post]]:
    if post_id:
        for post in posts:
            if post["id"] == post_id:
                return {"data": Post(**post)}
        raise HTTPException(status_code=404, detail="Book not found")
    return {"data": None}


@app.post("/books", response_model=Post, status_code=201)
async def create_book(book: PostCreate) -> Post:
    new_id = posts[-1]["id"] + 1 if posts else 1
    post_object = Post(id=new_id, **book.dict())
    posts.append(post_object.dict())
    return post_object


@app.put("/books/{id}", response_model=Post)
async def update_book(id: int, updated: PostCreate) -> Post:
    for index, post in enumerate(posts):
        if post["id"] == id:
            new_post = Post(id=id, **updated.dict())
            posts[index] = new_post.dict()
            return new_post

    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{id}")
async def delete_book(id: int) -> dict:
    for index, post in enumerate(posts):
        if post["id"] == id:
            posts.pop(index)
            return {"message": "Book deleted"}

    raise HTTPException(status_code=404, detail="Book not found")
