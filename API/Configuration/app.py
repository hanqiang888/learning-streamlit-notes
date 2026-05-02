import streamlit as st

st.set_page_config(
    page_title="韩宇哲",
    page_icon="78",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://www.hanyvzhe.com/help",
        "Report a bug": "https://www.hanyvzhe.com/bug",
        "About": "# 韩宇哲的个人项目",
    },
)
st.title('韩宇哲的首款app')
st.write('欢迎来到我的个人项目')

st.sidebar.title('我的项目')
st.sidebar.write('首页')
