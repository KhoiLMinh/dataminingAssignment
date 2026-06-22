from os.path import expanduser

import pandas as pd

df1 = pd.read_excel("D:/DSSV1.xlsx")
df2 = pd.read_excel("D:/DSSV2.xlsx")
df3 = pd.read_excel("D:/DSSV3.xlsx")
df4 = pd.read_excel("D:/DSSV4.xlsx")

df1 = df1.rename(columns={'Ho5': 'HoLot'})
df1 = df1.fillna(0)
df1['Ngay'] = df1['Ngay'].astype(int)
df1['Thang'] = df1['Thang'].astype(int)
df1['Nam'] = df1['Nam'].astype(int)

df2 = df2.rename(columns={'Họ Lót': 'HoLot', "Tên": "Ten"})
df2[['Nam', 'Thang', 'Ngay']] = df2['yyyy-mm-dd'].str.split('-', expand=True)
df2 = df2.fillna(0)
df2 = df2.drop('yyyy-mm-dd', axis=1)
df2['Ngay'] = df2['Ngay'].astype(int)
df2['Thang'] = df2['Thang'].astype(int)
df2['Nam'] = df2['Nam'].astype(int)

df3 = df3.rename(columns={'Unnamed: 0': 'STT', 'Unnamed: 1': 'MSSV', 'Unnamed: 2': 'HoLot', 'Unnamed: 3': 'Ten'})
df3[['Ngay', 'Thang', 'Nam']] = df3['dd/mm/yyyy'].str.split('/', expand=True)
df3 = df3.fillna(0)
df3 = df3.drop('dd/mm/yyyy', axis=1)
df3['Ngay'] = df3['Ngay'].astype(int)
df3['Thang'] = df3['Thang'].astype(int)
df3['Nam'] = df3['Nam'].astype(int)

df4 = df4.rename(columns={'Họ Lót': 'HoLot', "Tên": "Ten"})
df4[['Ngay', 'Thang', 'Nam']] = df4['dd-mm-yyyy'].str.split('-', expand=True)
df4 = df4.fillna(0)
df4 = df4.drop('dd-mm-yyyy', axis=1)
df4['Ngay'] = df4['Ngay'].astype(int)
df4['Thang'] = df4['Thang'].astype(int)
df4['Nam'] = df4['Nam'].astype(int)

df = pd.concat([df1, df2, df3, df4], ignore_index=True)
df['MSSV'] = df['MSSV'].astype(str)
df['HoLot'] = df['HoLot'].astype(str)
df['Ten'] = df['Ten'].astype(str)
df = df.drop("STT", axis=1)

df = df.replace({
    "Ngũyên": "Nguyễn",
    "Đaò": "Đào",
    "Duyn": "Duy",
    "Vơưng": "Vương",
    "Hoaì": "Hoài"
}, regex=True)

def is_valid_date(row):
    try:
        day = row['Ngay']
        mon = row['Thang']
        y = row['Nam']
        pd.Timestamp(day=day, month=mon, year=y)
        return True
    except:
        return False

def is_valid_data(row):
    if row["MSSV"] == "0" or row["HoLot"] == "0" or row["Ten"] == "0":
        return False
    return True

mask = df.apply(lambda row: is_valid_data(row) and is_valid_date(row), axis=1)
df_valid = df[mask]
df_invalid = df[~mask]

df_valid.to_excel("df_valid.xlsx", index=False)
df_invalid.to_excel("df_invalid.xlsx", index=False)