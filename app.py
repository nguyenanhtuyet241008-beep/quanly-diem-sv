import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# ---------- Dữ liệu ----------
data = {
    "Ho_ten":    ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.0, 9.0, 7.0, 6.0, 9.0, 7.0, 8.0, 10.0],
    "Giua_ky":    [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0],
    "Cuoi_ky":    [7.8, 8.0, 6.5, 9.2, 7.2, 5.7, 8.6, 6.9, 7.6, 9.3],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)


def xep_loai(d):
    if d >= 8.5:
        return "Giỏi"
    elif d >= 7.0:
        return "Khá"
    elif d >= 5.0:
        return "Trung bình"
    return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# ---------- Giao diện ----------
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm")
bang = df.rename(columns={"Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần",
                          "Giua_ky": "Giữa kỳ", "Cuoi_ky": "Cuối kỳ",
                          "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"})
st.dataframe(bang, width="stretch", hide_index=True)

st.subheader("Thống kê")
cao = df.loc[df["Tong_ket"].idxmax()]
thap = df.loc[df["Tong_ket"].idxmin()]
c1, c2 = st.columns(2)
c1.metric("Điểm trung bình của lớp", f"{df['Tong_ket'].mean():.2f}")
c2.metric("Số sinh viên đạt (≥ 5)", f"{(df['Tong_ket'] >= 5).sum()} / {len(df)}")
st.write(f"**Cao nhất:** {cao['Ho_ten']} ({cao['Tong_ket']})")
st.write(f"**Thấp nhất:** {thap['Ho_ten']} ({thap['Tong_ket']})")

st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write(f"- Chuyên cần: **{sv['Chuyen_can']}**")
st.write(f"- Giữa kỳ: **{sv['Giua_ky']}**")
st.write(f"- Cuối kỳ: **{sv['Cuoi_ky']}**")
st.write(f"- Điểm tổng kết: **{sv['Tong_ket']}**")
st.write(f"- Xếp loại: **{sv['Xep_loai']}**")

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="cornflowerblue")
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
st.pyplot(fig)

st.markdown("---")
st.caption("Sinh viên thực hiện: [Nguyễn Ánh Tuyết] - MSSV: [082308010274]")
