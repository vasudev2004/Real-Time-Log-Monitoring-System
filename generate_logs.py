import logging
import random
import time

# Configure logging
logging.basicConfig(
    filename="logs/application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

messages = {
    "INFO": [
        "Application started successfully",
        "User logged in",
        "Database connection established"
    ],
    "WARNING": [
        "High memory usage detected",
        "Response time is slow",
        "Disk space is running low"
    ],
    "ERROR": [
        "Database connection failed",
        "API request failed",
        "File not found"
    ],
    "CRITICAL": [
        "Server is shutting down",
        "Database server is unavailable"
    ]
}

while True:
    level = random.choice(list(messages.keys()))
    message = random.choice(messages[level])

    if level == "INFO":
        logging.info(message)
    elif level == "WARNING":
        logging.warning(message)
    elif level == "ERROR":
        logging.error(message)
    elif level == "CRITICAL":
        logging.critical(message)

    print(f"{level}: {message}")

    time.sleep(2)