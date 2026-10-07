from fastapi import FastAPI
from controllers.books_controller import router as books_router

app = FastAPI()

app.include_router(books_router)