from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.api.v1.tasks import router as task_router
from src.api.v1.projects import router as project_router

from src.exceptions import ModelNotFoundError, ModelAlreadyExistsError

app = FastAPI()


@app.exception_handler(ModelNotFoundError)
async def model_not_found_error(request, exc: ModelNotFoundError):
    return JSONResponse(status_code=404, content={"error": exc.message})


@app.exception_handler(ModelAlreadyExistsError)
async def model_already_exists_error(request, exc: ModelAlreadyExistsError):
    return JSONResponse(status_code=400, content={"error": exc.message})


app.include_router(task_router)
app.include_router(project_router)