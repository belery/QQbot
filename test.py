import asyncio
import send_group_message
async def test(msg:dict, websocket):
    if msg.get("raw_message") == "test":
        group_id = msg.get("group_id")
        print("gruop:", group_id, " test")
        msg = "success"
        await send_group_message(websocket, group_id, msg)
