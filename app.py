import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# Thiết lập tiêu đề trang web
st.set_page_config(page_title="靜力學形心計算工具", page_icon="📐", layout="centered")

# Tiêu đề hiển thị trên giao diện web
st.title("📐 AI輔助靜力學求解系統")
st.subheader("第九章：形心自動計算工具")
st.write("=== 114學年第二學期 靜力學期末加分專題 ===")

st.markdown("---")

# --- KHU VỰC NHẬP DỮ LIỆU (SIDEBAR) ---
st.sidebar.header("📥 輸入圖形數據 (Input Data)")

st.sidebar.subheader("【圖形 1 參數】")
shape1 = st.sidebar.selectbox("圖形 1 種類:", ['矩形 (Rectangle)', '三角形 (Triangle)'], key="shape1")
x1 = st.sidebar.number_input("坐標 x1 (cm):", value=2.0, key="x1")
y1 = st.sidebar.number_input("坐標 y1 (cm):", value=3.0, key="y1")
w1 = st.sidebar.number_input("寬度 b1 (cm):", value=4.0, min_value=0.1, key="w1")
h1 = st.sidebar.number_input("高度 h1 (cm):", value=6.0, min_value=0.1, key="h1")

st.sidebar.markdown("---")

st.sidebar.subheader("【圖形 2 參數】")
shape2 = st.sidebar.selectbox("圖形 2 種類:", ['矩形 (Rectangle)', '三角形 (Triangle)', '鏤空孔洞 (Hole)'], index=1, key="shape2")
x2 = st.sidebar.number_input("坐標 x2 (cm):", value=6.0, key="x2")
y2 = st.sidebar.number_input("坐標 y2 (cm):", value=3.0, key="y2")
w2 = st.sidebar.number_input("寬度 b2 (cm):", value=3.0, min_value=0.1, key="w2")
h2 = st.sidebar.number_input("高度 h2 (cm):", value=6.0, min_value=0.1, key="h2")

# --- KHU VỰC XỬ LÝ LOGIC & HIỂN THỊ KẾT QUẢ ---
if st.button("🚀 開始計算形心 (Calculate)", type="primary"):
    data = []
    
    # Tính toán hình 1
    a1 = w1 * h1 if shape1 == '矩形 (Rectangle)' else 0.5 * w1 * h1
    cx1 = x1 + (w1 / 2 if shape1 == '矩形 (Rectangle)' else w1 / 3)
    cy1 = y1 + (h1 / 2 if shape1 == '矩形 (Rectangle)' else h1 / 3)
    data.append({'Sub-area': '圖形 1', 'Area A (cm²)': a1, 'x_i (cm)': cx1, 'y_i (cm)': cy1, 'A*x_i (cm³)': a1*cx1, 'A*y_i (cm³)': a1*cy1})
    
    # Tính toán hình 2
    if shape2 == '矩形 (Rectangle)':
        a2 = w2 * h2
        cx2 = x2 + w2 / 2
        cy2 = y2 + h2 / 2
    elif shape2 == '三角形 (Triangle)':
        a2 = 0.5 * w2 * h2
        cx2 = x2 + w2 / 3
        cy2 = y2 + h2 / 3
    else: # Lỗ khoét (Diện tích âm)
        a2 = -(w2 * h2)
        cx2 = x2 + w2 / 2
        cy2 = y2 + h2 / 2
        
    data.append({'Sub-area': '圖形 2', 'Area A (cm²)': a2, 'x_i (cm)': cx2, 'y_i (cm)': cy2, 'A*x_i (cm³)': a2*cx2, 'A*y_i (cm³)': a2*cy2})
    
    # Tính tổng hợp
    df = pd.DataFrame(data)
    sum_A = df['Area A (cm²)'].sum()
    sum_Ax = df['A*x_i (cm³)'].sum()
    sum_Ay = df['A*y_i (cm³)'].sum()
    
    X_bar = sum_Ax / sum_A
    Y_bar = sum_Ay / sum_A
    
    # 1. Hiển thị bảng số liệu các bước tính
    st.subheader("📊 形心計算詳細步驟表格")
    st.dataframe(df, use_container_width=True)
    
    # 2. Hiển thị khối kết quả trực quan
    st.success(f"""
    🎯 **【系統分析最終結果】**
    * **總面積 ∑A** = {sum_A:.2f} cm²
    * **矩心總和 ∑A·x_i** = {sum_Ax:.2f} cm³  ⇒  **X̄ = {X_bar:.3f} cm**
    * **矩心總和 ∑A·y_i** = {sum_Ay:.2f} cm³  ⇒  **Ȳ = {Y_bar:.3f} cm**
    """)
    
    # 3. Vẽ đồ thị bằng Matplotlib đưa lên Web
    st.subheader("🖼️ 複合圖形與形心位置可視化")
    fig, ax = plt.subplots(figsize=(6, 4))
    
    rect1 = plt.Rectangle((x1, y1), w1, h1, fill=True, color='blue', alpha=0.3, label='Shape 1')
    ax.add_patch(rect1)
    
    if shape2 != '鏤空孔洞 (Hole)':
        rect2 = plt.Rectangle((x2, y2), w2, h2, fill=True, color='green', alpha=0.3, label='Shape 2')
        ax.add_patch(rect2)
    else:
        rect2 = plt.Rectangle((x2, y2), w2, h2, fill=True, color='white', hatch='//', edgecolor='red', label='Hole')
        ax.add_patch(rect2)
        
    ax.plot(X_bar, Y_bar, marker='o', color='red', markersize=10, label='Centroid (X̄, Ȳ)')
    
    ax.set_xlim(0, max(x1+w1, x2+w2) + 2)
    ax.set_ylim(0, max(y1+h1, y2+h2) + 2)
    ax.grid(True, linestyle='--')
    ax.set_xlabel("X-axis (cm)")
    ax.set_ylabel("Y-axis (cm)")
    ax.legend(loc='upper right')
    
    st.pyplot(fig)