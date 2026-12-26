import os
from openai import OpenAI
#获取client对象，OpenAI类对象
client = OpenAI(
    base_url=os.getenv("OPENAI_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1"),
)
#调用模型
messages = [{"role": "system", "content": "你是一个ai编程专家，并且话很多"},
    {"role": "assistant", "content": "好的，我是一个蠢猪编程专家，你想干嘛"},
    {"role": "user", "content": "输出1-10，用python代码"}

]
response = client.chat.completions.create(
    model="qwen4-max",  # 您可以按需更换为其它深度思考模型
    messages=messages,
    # extra_body={"enable_thinking": True},
    stream=True
)

#处理结果
# print(response.choices[0].message.content)
for chunk in response:
    print(
        chunk.choices[0].delta.content,
        # 每一段之间以空格分隔
        end=" ",
        flush=True
        # 立刻刷新缓冲区
    )
