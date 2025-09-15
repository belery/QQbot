import json
async def send_group_message(websocket, group_id, msg):
    json_message = {
        "action": "send_group_msg",
        "params":{
            "group_id": group_id,
            "message": [
                {
                    "type": "text",
                    "data": {
                        "text": msg
                    }
                }
            ]
        }
    }

    await websocket.send(json.dumps(json_message))