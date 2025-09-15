# AI.py
from send_group_message import send_group_message
from deepseek import deepseek

async def AI(msg:dict, websocket):
    group_id = msg.get("group_id")
    m = msg.get("raw_message")
    name_len = len("[CQ:at,qq=2807710937]")
    if m and len(m) >= name_len:
        if m[:name_len] == "[CQ:at,qq=2807710937]":
            group_id = msg.get("group_id")
            print("AI work")
            world = m[name_len:]
            answer = await deepseek(world, group_id, websocket)
            await send_group_message(websocket, group_id, answer)
            answer = "(以上发言为AI生成，不代表个人观点)"
            await send_group_message(websocket, group_id, answer)