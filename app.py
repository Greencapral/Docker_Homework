from fastapi import FastAPI
import uvicorn

from routers.api_routers import router as api_router
from routers.html_pages import router as html_pages

app = FastAPI()

app.include_router(api_router)
app.include_router(html_pages)


if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)