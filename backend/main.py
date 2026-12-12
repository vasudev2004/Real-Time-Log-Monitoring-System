from fastapi.middleware.cors import CORSMiddleware

from fastapi import WebSocket, WebSocketDisconnect
from backend.websocket_manager import manager

from fastapi import FastAPI, HTTPException
import sqlite3

import asyncio
from contextlib import asynccontextmanager

from backend.monitor import start_monitor
from backend.websocket_manager import manager

@asynccontextmanager
async def lifespan(app: FastAPI):

    loop = asyncio.get_running_loop()

    observer, handler = start_monitor(loop)

    yield

    observer.stop()
    observer.join()
    handler.file.close()


app = FastAPI(
    title="Real-Time Log Monitoring API",
    description="API for monitoring and analyzing application logs",
    version="1.0",
    lifespan=lifespan
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

DATABASE = "logs/logs.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.get("/")
def home():
    return {
        "message": "Real-Time Log Monitoring API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/logs")
def get_all_logs(limit: int = 100, level: str = None):

    connection = get_connection()

    if level:
        records = connection.execute(
            "SELECT * FROM logs WHERE level = ? ORDER BY id DESC LIMIT ?",
            (level.upper(), limit)
        ).fetchall()
    else:
        records = connection.execute(
            "SELECT * FROM logs ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()

    connection.close()

    return [dict(record) for record in records]


@app.get("/logs/{log_id}")
def get_log(log_id: int):

    connection = get_connection()

    record = connection.execute(
        "SELECT * FROM logs WHERE id = ?",
        (log_id,)
    ).fetchone()

    connection.close()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Log not found"
        )

    return dict(record)


@app.get("/stats")
def get_statistics():

    connection = get_connection()

    records = connection.execute(
        "SELECT level, COUNT(*) as total FROM logs GROUP BY level"
    ).fetchall()

    connection.close()

    statistics = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "CRITICAL": 0
    }

    for record in records:
        statistics[record["level"]] = record["total"]

    statistics["TOTAL"] = sum(statistics.values())

    return statistics
@app.websocket("/ws/logs")
async def websocket_logs(websocket: WebSocket):

    await manager.connect(websocket)

    try:
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        manager.disconnect(websocket)