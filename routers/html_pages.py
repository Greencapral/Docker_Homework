from fastapi import APIRouter,Request
from starlette.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", status_code=200)
async def index(request: Request):
    return templates.TemplateResponse('html_main_page.html', {"request": request})


