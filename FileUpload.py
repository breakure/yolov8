import streamlit as st

st.set_page_config(page_title="文件上传页面", layout="centered")
st.title("📤 文件上传示例")
st.write("请选择一个文件，然后点击按钮完成上传。")

uploaded_file = st.file_uploader("选择文件", type=["png", "jpg", "jpeg", "txt", "json", "csv", "py"])

if st.button("确认上传"):
    if uploaded_file is None:
        st.warning("请先选择一个文件")
    else:
        st.success(f"已上传：{uploaded_file.name}")
        st.write(f"文件大小：{uploaded_file.size / 1024:.2f} KB")
        st.write(f"文件类型：{uploaded_file.type or 'unknown'}")

        if uploaded_file.type.startswith("image/"):
            st.image(uploaded_file)
        else:
            content = uploaded_file.getvalue().decode("utf-8", errors="ignore")
            st.text_area("文件内容预览", content, height=220)