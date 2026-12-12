import re
from backend.database import initialize_db, insert_log


def process_log(line):

    pattern = r"(.+?) - (INFO|WARNING|ERROR|CRITICAL) - (.+)"

    match = re.match(pattern, line.strip())

    if match:

        timestamp = match.group(1)
        level = match.group(2)
        message = match.group(3)

        return {
            "timestamp": timestamp,
            "level": level,
            "message": message
        }

    return None


if __name__ == "__main__":

    initialize_db()

    with open("logs/application.log", "r") as file:

        for line in file:

            result = process_log(line)

            if result:

                insert_log(
                    result["timestamp"],
                    result["level"],
                    result["message"]
                )

                print("Saved:", result)