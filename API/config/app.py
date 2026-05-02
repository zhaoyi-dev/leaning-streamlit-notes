import streamlit as st

st.set_page_config(
    page_title="徐朝一的app",
    page_icon="😂",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'get help': 'https://wwwstructor.com/help',
        'report a bug': "https://www.structor.com/bug",
        'about': "https://www.structor.com/about"
    }
)

st.title("徐朝一的app")
st.write("这是一个简单的app，用于展示徐朝一的个人信息。")

st.sidebar.title("API列表")
st.sidebar.write("函数")