from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

posts = [
    {
        "id": 1,
        "title": "Learning FastAPI",
        "content": "FastAPI is a modern Python framework for building APIs."
    },
    {
        "id": 2,
        "title": "Learning Python",
        "content": "Python is a beginner-friendly programming language."
    }
]

@app.get("/",include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title":"Home"})
@app.get("/api/posts")
def get_posts():
    return posts