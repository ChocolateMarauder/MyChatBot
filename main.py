from openai import OpenAI, OpenAIError
from dotenv import load_dotenv
from storage import get_history, save_history, trim_history
from api import ask_ai
import os
load_dotenv()
MAX_TURNS = 5
def main():
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        raise SystemExit("未设置 DEEPSEEK_API_KEY 环境变量")
    client = OpenAI(api_key=api_key,base_url="https://api.deepseek.com")
    print("测试Deepseek API。输入'exit'以结束。保存上下文。")
    messages = get_history()
    while True:
        question = input("请输入你的问题: ")
        if question.strip().lower() == "exit":
            print("退出程序。")
            break
        elif not question.strip():
            print("问题不能为空，请重新输入。")
            continue
        try:
            ask_ai(client, messages, question)
            trim_history(messages, MAX_TURNS)
            save_history(messages)
        except OpenAIError as e:
            print(f"发生错误: {e}")

if __name__ == "__main__":
    main()
