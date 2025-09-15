
import asyncio
import uuid
import json
async def get_group_message (websocket, group_id): 
    echo_id = str(uuid.uuid4())
    json_message = {
        "action": "get_group_msg_history",  # 修正action名称
        "echo": echo_id,
        "params":{
            "group_id": group_id,
            "count": 200  # 获取最近50条消息
        }
    }
    await websocket.send(json.dumps(json_message))
    
    # 创建一个等待响应的协程
    try:
        # 等待并返回响应 (设置5秒超时)
        async def wait_for_response():
            async for message in websocket:
                response = json.loads(message)
                if response.get("echo") == echo_id:
                    return response
        
        # 使用asyncio.wait_for设置超时
        return await asyncio.wait_for(wait_for_response(), timeout=5.0)
    except asyncio.TimeoutError:
        print("获取群组历史消息超时")
        return None
