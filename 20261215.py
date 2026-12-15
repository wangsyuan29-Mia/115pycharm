import pandas as pd

# 1. 用 list 建立 stock1 (Series)
items = [120, 80, None, 60, 95, None, 110]
fruits = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]

stock1 = pd.Series(items)
print("stock1")
print(stock1)
print()

# 2. 加入水果索引建立 stock2
stock2 = pd.Series(items, index=fruits)
print("stock2")
print(stock2)
print()

# 3. 將 stock2 轉為字典 stock3
stock3 = stock2.to_dict()
print("stock3")
print(stock3)
print()

# 4. 輸出 Banana 的庫存值
print(f"Banana 庫存：{stock2['Banana']}")
print()

# 5. 缺值檢查與缺值數量
missing = stock2.isnull()
print("缺值檢查：")
print(missing)
print()
print(f"缺值數量：{missing.sum()}")

# 6. 將 stock2 存檔為 0520_stock1.csv
stock2.to_csv("0520_stock1.csv")