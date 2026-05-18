
from openai import OpenAI

client = OpenAI(
    api_key="sk-a8ba3a5d31174cb691b8a7c2359d76c9",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# 消息列表：保存对话历史
messages = []

print("===== AI 多轮对话已启动（输入 exit 退出）=====\n")

# 无限循环：一直聊天
while True:
    # 1. 用户输入
    user_input = input("你：")
    
    # 输入 exit 就退出
    if user_input.lower() == "exit":
        print("AI：再见！")
        break

    # 2. 把用户的话存入对话历史
    messages.append({"role": "user", "content": user_input})

    # 3. 发送请求给AI（带全部历史）
    result = client.chat.completions.create(
        model="qwen-plus",
        messages=messages
    )

    # 4. 获取AI回答
    ai_reply = result.choices[0].message.content
    print("AI：", ai_reply)

    # 5. 把AI的回答也存入历史
    messages.append({"role": "assistant", "content": ai_reply})