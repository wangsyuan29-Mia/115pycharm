import pandas as pd

file_path = r"C:\Users\student\Downloads\Grocery_Inventory_and_Sales_Dataset-selected-columns.csv"
df = pd.read_csv(file_path)

print("這個檔案裡的所有欄位：", df.columns.tolist())
print("\n前 3 筆資料長這樣：")
print(df.head(3))