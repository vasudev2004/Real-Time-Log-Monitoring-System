import os
import asyncio

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from backend.processor import process_log
from backend.database import initialize_db, insert_log
from backend.websocket_manager import manager

LOG_FILE = os.path.abspath("logs/application.log")


class LogHandler(FileSystemEventHandler):

    def __init__(self, loop):
        self.loop = loop
        self.file = open(LOG_FILE, "r", encoding="utf-8")
        self.file.seek(0, os.SEEK_END)

    def on_modified(self, event):

        if os.path.abspath(event.src_path) != LOG_FILE:
            return

        lines = self.file.readlines()

        for line in lines:

            result = process_log(line)

            if result:

                insert_log(
                    result["timestamp"],
                    result["level"],
                    result["message"]
                )

                print("New Log Saved:", result)

                asyncio.run_coroutine_threadsafe(
                    manager.broadcast(result),
                    self.loop
                )


def start_monitor(loop):

    initialize_db()

    handler = LogHandler(loop)

    observer = Observer()

    observer.schedule(
        handler,
        path="logs",
        recursive=False
    )

    observer.start()

    print("Real-Time Log Monitoring Started!")

    return observer, handler