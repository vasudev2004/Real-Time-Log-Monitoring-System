import asyncio
import websockets


async def test_connection():

    uri = "ws://127.0.0.1:8000/ws/logs"

    async with websockets.connect(uri) as websocket:

        print("Connected to WebSocket!")
        print("Waiting for messages...")

        while True:

            message = await websocket.recv()

            print("Received:", message)


asyncio.run(test_connection())