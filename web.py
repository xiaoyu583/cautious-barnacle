import streamlit as st
import random

# 页面配置
st.set_page_config(page_title="五一请假申请", layout="centered")

# 你的表情包直链
init_img = "https://i.ibb.co/LzjG3vVD/init.jpg"
happy_img = "https://i.ibb.co/PZvsPcJh/happy.jpg"
sad_img   = "https://i.ibb.co/8v0xxdg/sad.jpg"

# 初始化状态
if "state" not in st.session_state:
    st.session_state.state = "waiting"  # waiting / accepted
if "swap_order" not in st.session_state:
    st.session_state.swap_order = False

# 显示表情包
if st.session_state.state == "accepted":
    show_img = happy_img
elif st.session_state.state == "sad":
    show_img = sad_img
else:
    show_img = init_img

# 居中标题和文案
st.markdown("<h2 style='text-align:center;'>穷苦大学生向你发送了一封五一请假条</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px;'>望你即刻批准，是否接受？</p>", unsafe_allow_html=True)

# 居中显示表情包
st.image(show_img, width=320)

# 按状态决定按钮顺序
if not st.session_state.swap_order:
    col_accept, col_reject = st.columns(2)
else:
    col_reject, col_accept = st.columns(2)

# 接受按钮
with col_accept:
    if st.button("✅ 接受", use_container_width=True):
        st.session_state.state = "accepted"
        st.rerun()

# 拒绝按钮：和接受一样大，点击后交换位置+触发状态
if st.session_state.state != "accepted":
    with col_reject:
        # 用纯Streamlit按钮实现拒绝逻辑
        if st.button("❌ 拒绝", use_container_width=True):
            # 点击拒绝：交换按钮位置
            st.session_state.swap_order = not st.session_state.swap_order
            # 同时触发伤心状态
            if st.session_state.state != "sad":
                st.session_state.state = "sad"
            st.rerun()

# 接受成功文案
if st.session_state.state == "accepted":
    st.markdown("<h3 style='text-align:center;color:green'>轻舟已过高铁站，五一快乐我亲爱的导！</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center'>大学生狂喜，祝您假期愉快！🎉</p>", unsafe_allow_html=True)