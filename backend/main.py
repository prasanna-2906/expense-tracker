"""App entry point: wires middleware, routers, and error handling."""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_redoc_html
from fastapi.responses import JSONResponse

from config import CORS_ORIGINS
from database import mongo
from routes import budget_routes, expense_routes, summary_routes
from utils.errors import InvalidInputError, NotFoundError


@asynccontextmanager
async def lifespan(app: FastAPI):
    mongo.connect()
    await mongo.init_indexes()
    yield
    mongo.close()


app = FastAPI(
    title="BudgetPulse API",
    description="Expenses, monthly budgets, and budget alerts. Three-tier: routes -> controllers -> repositories -> MongoDB.",
    version="1.0.0",
    lifespan=lifespan,
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(NotFoundError)
async def not_found_handler(_: Request, exc: NotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(InvalidInputError)
async def invalid_input_handler(_: Request, exc: InvalidInputError):
    return JSONResponse(status_code=422, content={"detail": str(exc)})


@app.get("/api/health", tags=["Health"])
async def health():
    return {"status": "ok"}


@app.get("/redoc", include_in_schema=False)
async def custom_redoc_html():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - ReDoc",
        redoc_js_url="https://cdn.jsdelivr.net/npm/redoc@2.1.5/bundles/redoc.standalone.js",
    )


app.include_router(expense_routes.router)
app.include_router(budget_routes.router)
app.include_router(summary_routes.router)