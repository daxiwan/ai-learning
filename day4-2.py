
import gradio as gr
from openai import OpenAI

# 配置阿里云通义千问
client = OpenAI(
    api_key="sk-a8ba3a5d31174cb691b8a7c2359d76c9",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# 核心：Gradio 多轮对话函数
def chat_response(message, history):
    # 把 Gradio 的历史记录 转成 AI 需要的格式
    messages = []
    
    # 加载之前的对话
    for human, ai in history:
        messages.append({"role": "user", "content": human})
        messages.append({"role": "assistant", "content": ai})
    
    # 加入最新问题
    messages.append({"role": "user", "content": message})

    # 调用 AI
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=messages
    )

    # 返回 AI 回答
    return response.choices[0].message.content

# ========== 创建 Gradio 网页界面 ==========
gr.ChatInterface(
    fn=chat_response,        # 对话函数
    title="我的AI聊天机器人",
    description="用阿里云通义千问 + Gradio 制作"
).launch(share=False)        # launch() 启动网页