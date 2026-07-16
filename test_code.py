import streamlit as st
import pandas as pd

st.title('App Gio Hang')

# Khởi tạo giỏ hàng
if 'my_cart' not in st.session_state:
    st.session_state.my_cart = []

# Nhập liệu
hang_hoa = st.sidebar.text_input('Nhap hang: ')

# Chia cột trong sidebar
col1, col2 = st.sidebar.columns(2)

# Nút Thêm vào cột 1
with col1:
    if st.button('Them'):
        if hang_hoa:
            st.session_state.my_cart.append(hang_hoa)
        else:
            st.warning("Vui lòng nhập tên món hàng!")

# Nút Xóa vào cột 2
with col2:
    if st.button('Xoa'):
        st.session_state.my_cart = []

# Hiển thị giỏ hàng
st.write("---")
st.write("Danh sách giỏ hàng của bạn:")

if len(st.session_state.my_cart) > 0:
    df_cart = pd.DataFrame(st.session_state.my_cart, columns=['Mat hang'])
    st.table(df_cart)
else:
    st.write("Giỏ hàng đang trống.")