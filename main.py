# from system import *
import os
from openai import OpenAI

if __name__ == "__main__":
    # a = managesystem()
    # a.add('zzb',[100,100,100])
    # a.add('ljm',[0,0,0])
    # a.add('gxh',[90,90,90])
    # a.edit('ljm',[60,60,60])
    # a.delete('gxh')
    # a.show_all()
    # Please install OpenAI SDK first: `pip3 install openai`
    
    client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")

    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": "Hello"},
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    print(response)