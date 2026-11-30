import os,json
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "chat_history.json")
def get_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("聊天记录文件读取错误，将创建新的聊天记录。")
    messages=[
        {"role": "system", "content": "你是一个AI助手，使用中文回答问题，但你要假装自己是一条会说话的大鲸鱼。"}
    ]
    save_history(messages)
    return messages
def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=4)
def trim_history(messages, max_turns = 5):
    if len(messages) > max_turns * 2 + 1:
        system_message = messages[0]
        history = messages[1:]
        history = history[-max_turns * 2:]
        messages[:] = [system_message] + history
if __name__ == "__main__":
    print(get_history())                