total_input_tokens, total_output_tokens, total_tokens = 0, 0, 0
def ask_ai(client,messages,question):
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages + [
            {"role": "user", "content": question}
        ],
        stream=True,
        stream_options={"include_usage": True}
    )
    answer = ""
    print("AI：", end="", flush=True)
    for chunk in response:
        if chunk.choices:
            content = chunk.choices[0].delta.content
            if content:
                print(content, end="", flush=True)
                answer += content
        if chunk.usage:
            print(f"\n本次请求输入Token数: {chunk.usage.prompt_tokens}")
            print(f"本次请求输出Token数: {chunk.usage.completion_tokens}")
            print(f"本次请求总Token数: {chunk.usage.total_tokens}")
            global total_input_tokens, total_output_tokens, total_tokens
            total_input_tokens += chunk.usage.prompt_tokens
            total_output_tokens += chunk.usage.completion_tokens
            total_tokens += chunk.usage.total_tokens
    messages.append({"role": "user", "content": question})
    messages.append({"role": "assistant", "content": answer})
    return messages