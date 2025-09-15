from openai import OpenAI
from get_group_message import get_group_message

async def deepseek(world, group_id, websocket):
    client = OpenAI(api_key="sk-36baf081bf1f4676a014ddce3e588f58", base_url="https://api.deepseek.com")
    
    # 获取群聊历史
    history_data = await get_group_message(websocket, group_id)
    
    # 格式化历史消息为文本
    history_text = ""
    if history_data and 'data' in history_data and 'messages' in history_data['data']:
        messages = history_data['data']['messages']
        formatted_messages = []
        for msg in reversed(messages[-150:]):  # 只取最近20条消息
            if((msg.get('sender', {}))['nickname'] == "猫尾耗子"):
                sender = msg.get('sender', {})
                sender_name = sender.get('card') or sender.get('nickname') or str(sender.get('user_id', '未知用户'))
                content = msg.get('message', '')
            # 简化消息内容显示
                if isinstance(content, list):
                    content_text = ''.join([item.get('data', {}).get('text', '') if item.get('type') == 'text' else f"[{item.get('type')}]" for item in content])
                else:
                    content_text = str(content)
            
            formatted_messages.append(f"{sender_name}: {content_text}")
        
        history_text = "\n".join(formatted_messages)

    response = client.chat.completions.create(
        model = "deepseek-reasoner",
        messages = [
            {"role":"system", "content":"你是一个"},
            {"role":"system","content":"以下是你之前的发言，当有人跟你聊天时，你需要模仿之前的发言，并做出回答"},
            {"role":"system","content":history_text},
            {"role":"user", "content":world}
        ],
        temperature = 0,
        stream=False
        
    )
    return response.choices[0].message.content