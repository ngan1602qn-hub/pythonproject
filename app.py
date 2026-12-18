import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1 . Tieu de ung dung
st.title("QUAN LY DIEM SINH VIEN")

# 2. Tao du lieu 10 sinh vien
data = {
   " Ho va ten":[
        " Nguyen Kim Ngan",
        "Phan Minh Phat",
        "Tran Bao Tri",
        "Vo Minh Luong",
        "Vo Thanh Thao",
        "Nguyen Phan Ngọc Diem",
        "Ngo Nguyen Khang",
        "Vo Nguyen Gia Han",
        "Bui Nguyen Minh Thuy",
        "Pham Khanh Ha" ,
        ],
    "Chuyen can":[9,8,7,6,8,7,4,5,9,5],
    "Giua ki":[8,9,5,6,7,8,5,8,9,6],
    "Cuoi ki":[9,8,7,6,9,8,5,6,8,9]}
df = pd.DataFrame(data)

# 3. Tinh diem tong ket
df["Tong ket"] = (
    0.2 * df["Chuyen can"]
    + 0.3 * df["Giua ki"]
    + 0.5 * df["Cuoi ki"]
).round(2)

# 4. Ham xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "Kha"
    elif diem >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


df["Xep loai"] = df["Tong ket"].apply(xep_loai)

# 5.  Hien thi bang diem
st.subheader("Bang diem 10 sinh vien")
st. dataframe(df, use_container_width=True)

# 6. Thong ke
diem_trung_binh = df["Tong ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong ket"].idxmin()]
so_sinh_vien_dat = (df["Tong ket"] >= 5).sum()

st.subheader("Thong ke ket qua")

st.write("Diem trung binh lop:", round(diem_trung_binh, 2))
st.write("Sinh vien cao nhat:")
st.write(sinh_vien_cao_nhat)
st.write("Sinh vien thap nhat:")
st.write(sinh_vien_thap_nhat)
st.write("So sinh vien dat:", so_sinh_vien_dat)

# 7. Tra cuu sinh vien
st.subheader("Tra cuu sinh vien")

ten_sv = st.selectbox(
    "Chon sinh vien:",
    df[" Ho va ten"]
)

sv = df[df["Ho va ten"] == ten sv].iloc[0]

st.write("Ho ten:", sv[" Ho_va_ten"])
st.write("Chuyen can:", sv["Chuyen_can"])
st.write("Giua ky:", sv["Giua_ki"])
st.write("Cuoi ky:", sv["Cuoi_ki"])
st.write("Tong ket:", sv["Tong_ket"])
st.write("Xep loai:", sv["Xep_loai"])

# 8. Bieu do diem tong ket
st.subheader("Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(12, 5))

ax.bar(df["Ho_va_ten"], df["Tong_ket"])

ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlabel("Ho va ten")
ax.set_ylabel("Tong ket")
ax.set_ylim(0, 10)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 9. Thong tin nguoi tao
st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Nguoi thuc hien: Nguyen Kim Ngan<br>
        MSSV: 051308003193
    </div>
    """,
    unsafe_allow_html=True
)

