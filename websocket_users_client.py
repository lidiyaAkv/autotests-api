import asyncio

import websockets


async def client():
    connection = await websockets.connect('ws://localhost:8765')
    async with connection as websocket:
        message = 'Привет, сервер!'
        print(f'Отправка: {message}')
        await websocket.send(message)

        for _ in range(5):
            response = await websocket.recv()
            print(response)


asyncio.run(client())
