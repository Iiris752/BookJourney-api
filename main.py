from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from controllers.authors_controller import router as authors_router
from controllers.book_authors_controller import router as book_authors_router
from controllers.book_genres_controller import router as book_genres_router
from controllers.book_search_controller import router as book_search_router
from controllers.books_controller import router as books_router
from controllers.genres_controller import router as genres_router
from controllers.journal_entries_controller import router as journal_entries_router
from controllers.notes_controller import router as notes_router
from controllers.reading_goal_controller import router as reading_goal_router
from controllers.reviews_controller import router as reviews_router
from controllers.user_books_controller import router as user_books_router
from controllers.users_controller import router as users_router
from custom_exceptions.business_rule_exception import BusinessRuleException
from controllers.book_import_controller import router as book_import_router


app = FastAPI()

#Cors ongelman ratkaisu frontendia varten
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8443",
        "http://127.0.0.1:8443",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#routerit
app.include_router(books_router)
app.include_router(users_router)
app.include_router(reading_goal_router)
app.include_router(reviews_router)
app.include_router(notes_router)
app.include_router(journal_entries_router)
app.include_router(user_books_router)
app.include_router(authors_router)
app.include_router(genres_router)
app.include_router(book_authors_router)
app.include_router(book_genres_router)
app.include_router(book_search_router)
app.include_router(book_import_router)



#business rule exceptionin handler
@app.exception_handler(BusinessRuleException)
async def handle_business_rule_exception(
    request: Request,
    exc: BusinessRuleException,
):

    return JSONResponse(
        status_code=400,
        content={
            "message": str(exc)
        },
    )