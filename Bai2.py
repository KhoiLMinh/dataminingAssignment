import pandas as pd
from datetime import date
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel("df_valid.xlsx")

df['NgaySinh'] = pd.to_datetime(
    dict(year=df["Nam"], month=df["Thang"], day=df["Ngay"])
)
#a
nguoi_gia_nhat=df.loc[df["NgaySinh"].idxmin()]
nguoi_tre_nhat=df.loc[df["NgaySinh"].idxmax()]

today = date.today()
def tinh_tuoi(row):
    age=today.year - row["NgaySinh"].year
    if(today.month, today.day) < (row["Thang"], row["Ngay"]):
        age-=1
    return age

df["Tuoi"] = df.apply(tinh_tuoi, axis=1)

#b
tuoi_tb = df["Tuoi"].mean()
print("Tuổi trung bình:", tuoi_tb)
#c
so_luong_theo_tuoi = df.groupby("Tuoi")["MSSV"].count()
print(so_luong_theo_tuoi)
#d
mode_tuoi = df["Tuoi"].mode()
median_tuoi = df["Tuoi"].median()

print("Mode tuoi la", mode_tuoi)

print("Median tuoi la", median_tuoi)

print("===================")

bang_thong_ke = pd.crosstab(index=df["Nam"], columns=df["Thang"])
bang_thong_ke = bang_thong_ke.reindex(columns=range(1, 13), fill_value=0)
bang_thong_ke["Tong theo cot"] = bang_thong_ke[list(range(1, 13))].sum(axis=1)
print(bang_thong_ke)
print("===================")

thang12 = df[df["Thang"] == 12].groupby("Nam").size()

print(thang12)
thang12.plot(kind="bar", figsize=(8, 5))

plt.xlabel("Năm")
plt.ylabel("Số lượng sinh tháng 12")
plt.title("Số lượng sinh tháng 12 theo từng năm")
plt.grid(axis="y")
plt.show()

print("==================")
bang = df[df["Thang"] == 12].groupby("Nam").size().reset_index(name="SoLuong")

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
x = bang["Nam"]
y = np.zeros(len(bang))
z = bang["SoLuong"]
ax.bar3d(x, y, np.zeros_like(z), 0.8, 0.8, z)
ax.set_xlabel("Năm")
ax.set_ylabel("Tháng 12")
ax.set_zlabel("Số lượng")
ax.set_title("Số lượng sinh tháng 12 theo năm")

plt.show()