import websockets
import asyncio
import json
import requests
import csv
from openai import OpenAI
import uuid
import os
from datetime import datetime
from AI import AI
from test import test
async def main():
    async with websockets.connect("ws://127.0.0.1:3000") as websocket:
        print("connected to WebSocket server")
        async for message in websocket:
            msg = json.loads(message)
            await AI(msg, websocket)
            await test(msg, websocket)

asyncio.run(main())