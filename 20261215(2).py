import pandas as pd

products = ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"]
prices = [30, 20, 25, 60, 45, 35]
sales = [100, 150, 80, 60, 90, 54]

# 1. 使用「字典」建立 DataFrame
df_dict = pd.DataFrame({
    "Product": products,
    "Price": prices,
    "Sales": sales
})

# 2. 使用「列表（子列表）」建立 DataFrame
rows = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54]
]
df_list = pd.DataFrame(rows, columns=["Product", "Price", "Sales"])

# 3. 觀察前 5 筆與後 5 筆內容
print(df_dict.head(5))
print(df_dict.tail(5))

# 4. 使用 describe() 計算數值欄位統計資訊，並四捨五入到小數點後 2 位
stats = df_dict.describe().round(2)
print(stats)

# 5. 將統計資訊儲存為 0520_stock2.csv
stats.to_csv("0520_stock2.csv")