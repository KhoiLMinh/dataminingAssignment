import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("D:/Full_Mark_2020.csv")

df = df.rename(columns={"Unnamed: 0": "STT", "Code": "Ma", "LichSu": "Lichsu", "city": "Tinhthanh"})
df["Vatli"] = pd.to_numeric(df["Vatli"], errors='coerce')
df["Tinhthanh"] = pd.to_numeric(df["Tinhthanh"], errors="coerce")

print(df)
print(df.info())

duplicate_rows = df[df.duplicated(subset="Ma")]
print(duplicate_rows)
df = df.drop_duplicates(subset="Ma")  #lay ra cac ma bi trung xong r xoa no di
print(df)
print("So thi sinh du thi:", len(df))
print("So bai thi mon Toan: ", df['Toan'].count())

df_toan = df['Toan'].dropna()
bins = [i / 10 for i in range(0, 101, 2)]
plt.figure(figsize=(18, 10))
plt.hist(df_toan, bins=bins, edgecolor='black')
plt.title("Pho diem mon Toan")
plt.xlabel("Diem")
plt.ylabel("Soluong")
# plt.show()

#tinh diem
avarage_DiemToan = df_toan.mean()
mode_DiemToan = df_toan.mode()
median_DiemToan = df_toan.median()

print("Trung binh diem toan: ", avarage_DiemToan)
print("Mode diem toan: ", mode_DiemToan)
print("Median diem toan: ", median_DiemToan)
print("Do lech chuan: ", df_toan.std())

# print(df["Toan"].describe())

df_hanoi =df[df["Tinhthanh"] == 1].copy()
df_hcm = df[df["Tinhthanh"] == 2].copy()

print("So luong thi sinh Ha noi", len(df_hanoi))
print("So luong thi sinh HCM", len(df_hcm))

df_toan_hanoi = df_hanoi["Toan"].dropna()
plt.figure(figsize=(18, 10))
plt.hist(df_toan_hanoi, bins=bins, edgecolor='black')
plt.title("Pho diem mon Toan cua Ha Noi")
plt.xlabel("Diem")
plt.ylabel("Soluong")
# plt.show()

thi_ca_hai = df_hanoi[(df_hanoi["KHXH"].notnull()) & (df_hanoi["KHTN"].notnull())]
if len(thi_ca_hai) > 0:
    print("Co ca thi sinh thi KHTN va KHXH")
    print(thi_ca_hai)
else:
    print("K co thi sinh thi KHTN va KHXH")

df_hanoi["DiemTongCong"] = df[["Toan", "Nguvan", "Ngoaingu", "KHTN", "KHXH"]].sum(axis=1)
print(df_hanoi["DiemTongCong"])

print("======")
df_tong_cong = df_hanoi["DiemTongCong"].dropna()
plt.figure(figsize=(18, 10))
plt.hist(df_tong_cong, bins=bins, edgecolor='black')
plt.title("Pho diem mon Tong cong cua Ha Noi")
plt.xlabel("Diem")
plt.ylabel("Soluong")
plt.show()

print(df_hanoi["DiemTongCong"].describe())

print("===Cau 4==")
monThi = ["Toan", "Nguvan", "Ngoaingu", "Diali", "GDCD", "Hoahoc", "Lichsu", "Hoahoc", "Sinhhoc", "Vatli"]
df_hcm["TongDiem"] = df[monThi].sum(axis=1)
df_hcm["SoMonThi"] = df[monThi].count(axis=1)
df_hcm["DiemXepLoai"] = df_hcm["Tongdiem"] / df_hcm["SoMonThi"]

# def xep_loai(row):
#     diemThi = row[monThi].dropna()
#
#     if(diem < 5) or (diemThi <= 1).any():

