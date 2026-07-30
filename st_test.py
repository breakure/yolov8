import os
from openai import OpenAI
import streamlit as st

client = OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")
assistant_type = "You are a helpful assistant"

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": assistant_type}
    ]

st.set_page_config(page_title="聊天助手")


print(st.session_state.messages)
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

prompt = st.chat_input("请输入您的问题：", key="user_input")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    response = client.chat.completions.create(
            model="deepseek-v4-pro",
            messages=st.session_state.messages,
            stream=True,
            reasoning_effort="high",
            extra_body={"thinking": {"type": "enabled"}}
        )
   

    message_placeholder = st.empty()
    full_response = ""
    for message in response:
        if message.choices[0].delta.content:
            full_response += message.choices[0].delta.content
            message_placeholder.chat_message("assistant").write(full_response + "▌")

    message_placeholder.chat_message("assistant").write(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
    # print(response.choices[0].message.content)
