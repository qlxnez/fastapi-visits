import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from redis import Redis
from redis.exceptions import RedisError

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = Redis.from_url(
        os.getenv("REDIS_URL", "redis://localhost:6379/0"),
        socket_connect_timeout=1,
        socket_timeout=1,
    )
    try:
        yield
    finally:
        app.state.redis.close()


app = FastAPI(title="Счётчик посещений", lifespan=lifespan)


@app.exception_handler(RedisError)
async def redis_error(request: Request, exc: RedisError):
    return JSONResponse(status_code=503, content={"status": "redis_unavailable"})


@app.get("/")
def home(request: Request):
    """Увеличить счётчик посещений и вернуть новое значение."""
    visits = request.app.state.redis.incr("visits")
    return {"message": "Привет, FastAPI!", "visits": visits}


@app.get("/health")
def health(request: Request):
    """Проверить подключение к Redis без изменения счётчика."""
    request.app.state.redis.ping()
    return {"status": "ok"}
