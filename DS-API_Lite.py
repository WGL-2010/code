from openai import OpenAI

#密码
mm=input("密码:")

#初始化信息
client=OpenAI(api_key = f"密钥{mm}",
            #密钥，这是我想到兼顾快速和安全的折中办法，当然你可以改
    base_url = "https://api.deepseek.com")#地址

#发送及获取回复
def chat(ask):
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",#模型
            messages=[{"role":"user","content":ask}],
            stream=False
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"网络或API错误:{e}"

#主程序
while True:
    ask=input("用户:")
    if ask=="0"or ask=="退出":
        break
    print("AI:",end="")#提示用户程序在运行
    print(chat(ask))
