# 5-dars
# from fastapi import FastAPI, Depends
# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
# from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
# from typing import Annotated, AsyncGenerator
# from pydantic import BaseModel
# from sqlalchemy.sql import select
# DATABASE_URL = "postgresql+asyncpg://postgres:123@localhost:5432/base"
#
# app = FastAPI()
#
# engine = create_async_engine(DATABASE_URL, echo=True)
#
# AsyncSessionLocal = async_sessionmaker(
#     engine,
#     expire_on_commit=False
# )
#
#
# async def get_session() -> AsyncGenerator[AsyncSession, None]:
#     async with AsyncSessionLocal() as session:
#         yield session
#
#
# SessionDep = Annotated[AsyncSession, Depends(get_session)]
#
#
# class Base(DeclarativeBase):
#     pass
#
#
# class Book(Base):
#     __tablename__ = "books"
#
#     id: Mapped[int] = mapped_column(primary_key=True)
#     title: Mapped[str]
#     author: Mapped[str]
#
#
# class BookAddSchema(BaseModel):
#     title: str
#     author: str
#
#
# class BookSchema(BookAddSchema):
#     id: int
#
#     class Config:
#         from_attributes = True  # SQLAlchemy → Pydantic
#
#
# @app.post("/setup_database")
# async def setup_database():
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)
#     return {"ok": True}
#
#
# @app.post("/books", response_model=BookSchema)
# async def add_book(data: BookAddSchema, session: SessionDep):
#     new_book = Book(title=data.title, author=data.author)
#     session.add(new_book)
#     await session.commit()
#     await session.refresh(new_book)
#     return new_book
#
#
# @app.get("/books")
# async def get_books(session: SessionDep):
#     query = select(Book)
#     result = await session.execute(query)
#     return result.scalars().all()

# 6-dars
# from fastapi import FastAPI, Depends, HTTPException, Response
# from authx import AuthX, AuthXConfig
# from pydantic import BaseModel
#
# app = FastAPI()
#
# config = AuthXConfig()
# config.JWT_SECRET_KEY = "secret"
# config.JWT_ACCESS_COOKIE_NAME = "my_token"
#
# security = AuthX(config=config)
#
#
# class UserLoginSchema(BaseModel):
#     username: str
#     password: str
#
#
# @app.post("/login")
# async def login(creds: UserLoginSchema, response: Response):
#     if creds.username == "test" and creds.password == "test":
#         token = security.create_access_token(uid="123")
#         return {"access_token": token}
#
#     raise HTTPException(status_code=401, detail="Incorrect username or password")
#
#
# @app.get("/protected")
# async def protected(user=Depends(security.access_token_required)):
#     return {"msg": "Yo"}
# 7-dars
# from fastapi import FastAPI, BackgroundTasks
# import time
# import asyncio
#
# app = FastAPI()
#
#
# def sync_task():
#     time.sleep(2)
#     print("sync hggg done")
#
#
# async def async_task():
#     await asyncio.sleep(5)
#     print("async task done")
#
#
# @app.post("/")
# async def some_route(bg_tasks: BackgroundTasks):
#     bg_tasks.add_task(sync_task)
#     return {"ok": True}

# 8-dars
# from fastapi import FastAPI, File, UploadFile
# from fastapi.responses import FileResponse
# from starlette.responses import StreamingResponse
#
# app = FastAPI()
#
#
# @app.post("/files/")
# async def upload_file(uploaded_file: UploadFile):
#     file = uploaded_file.file
#     filename = uploaded_file.filename
#     with open(f"1_{filename}", "wb") as f:
#         f.write(file.read())
#
#
# @app.post("/multiple_files")
# async def uploads_files(uploaded_files: list[UploadFile]):
#     for uploaded_files in uploaded_files:
#         file = uploaded_files.file
#         filename = uploaded_files.filename
#         with open(f"1_{filename}", "wb") as f:
#             f.write(file.read())
#
#
# @app.get("/files/{filename}")
# async def get_files(filename: str):
#     return FileResponse({filename})
#
#
# def interfile(filename: str):
#     with open(filename, "rb") as file:
#         while chunk := file.read(1024 * 1024):
#             yield chunk
#
#
# @app.get("/files/streaming/{filename")
# async def get_streaming_file(filename: str):
#     return StreamingResponse(interfile(filename), media_type="video/mp4")

# 9-dars
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
#
# app = FastAPI()
#
# books = [
#     {"id": 1, "title": "Book 1", "author": "Author 1"},
#     {"id": 2, "title": "Book 2", "author": "Author 2"},
#     {"id": 3, "title": "Book 3", "author": "Author 3"},
# ]
#
#
# class BookSchema(BaseModel):
#     title: str
#     author: str
#
#
# @app.get(
#     "/books",
#     tags=["books"],
#     summary="Get all books",
#     description="<h1>Get all books</h1>"
# )
# def get_books():
#     return books
#
#
# @app.post("/books", tags=["books"])
# def add_book(book: BookSchema):
#     new_book_id = len(books) + 1
#     books.append({"id": new_book_id, "title": book.title, "author": book.author})
#     return {"sucess": True, "massage": "Books added"}
#
#
# @app.put("/books/{book_id}", tags=["books"])
# def change_book(book_id: int, book: BookSchema):
#     match = [book for book in books if book["id"] == book_id]
#     match[0]["title"] = book.title


from fastapi import FastAPI
import uvicorn

app = FastAPI()


# @app.get("/users")
# async def get_users():
#     return [{"id": 1, "name": "John Doe"}]

@app.get("/users", tags=["users"], sammary="Get all users")
async def get_users():
    return [{"id": 1, "name": "John Doe"}]


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
