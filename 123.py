import pandas as pd

# 1. 讀取完整版 CSV 檔案
file_path = r"C:\Users\student\Downloads\Grocery_Inventory_and_Sales_Dataset.csv"
df = pd.read_csv(file_path)

print("實際欄位名稱：", df.columns.tolist())

# 自動對應商品名稱、庫存、單價與銷量欄位
name_col = next((c for c in df.columns if "name" in c.lower() and "supplier" not in c.lower()), None)
if not name_col:
    name_col = next((c for c in df.columns if "product" in c.lower() and "id" not in c.lower()), df.columns[0])

stock_col = next((c for c in df.columns if "stock" in c.lower() or "inventory" in c.lower()), None)
price_col = next((c for c in df.columns if "price" in c.lower()), None)
sales_col = next(
    (c for c in df.columns if any(k in c.lower() for k in ["sales", "sold", "volume", "turnover", "demand"])),
    None,
)

print(f"配對結果 -> 商品名: {name_col} | 庫存: {stock_col} | 單價: {price_col} | 銷量: {sales_col}\n")

# 2. 資料清理：去除貨幣符號與千分位逗號並轉為數值
for col in [stock_col, price_col, sales_col]:
    if col:
        if df[col].dtype == "object":
            df[col] = df[col].astype(str).str.replace(r"[\$,]", "", regex=True)
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# ---------------------------------------------------------
# 1. 計算每個商品的總庫存價值 (Stock_Quantity * Unit_Price)
# ---------------------------------------------------------
if stock_col and price_col:
    df["Total_Inventory_Value"] = df[stock_col] * df[price_col]
    inv_by_product = (
        df.groupby(name_col)["Total_Inventory_Value"]
        .sum()
        .sort_values(ascending=False)
    )
    print("--- 1. 各商品總庫存價值（前 10 名） ---")
    print(inv_by_product.head(10).to_string())
else:
    print("[提示] 缺少庫存或單價欄位，無法計算總庫存價值。")

# ---------------------------------------------------------
# 2. 找出最暢銷商品 (依銷售量加總排序)
# ---------------------------------------------------------
if sales_col:
    sales_by_product = (
        df.groupby(name_col)[sales_col]
        .sum()
        .sort_values(ascending=False)
    )
    print("\n--- 2. 最暢銷商品 ---")
    print(f"最暢銷商品：{sales_by_product.index[0]}（總銷量：{sales_by_product.iloc[0]:,.0f}）")
    print("\n銷量排行前 10 名：")
    print(sales_by_product.head(10).to_string())
else:
    print("\n[提示] 仍找不到銷售量欄位，請貼上『實際欄位名稱』讓我手動指定。")

# ---------------------------------------------------------
# 3. 計算 9 折後的收入 (銷售量 * 單價 * 0.9)
# ---------------------------------------------------------
if sales_col and price_col:
    df["Original_Revenue"] = df[sales_col] * df[price_col]
    df["Discounted_Revenue_90"] = df["Original_Revenue"] * 0.9

    rev_by_product = (
        df.groupby(name_col)[["Original_Revenue", "Discounted_Revenue_90"]]
        .sum()
        .sort_values(by="Discounted_Revenue_90", ascending=False)
    )
    print("\n--- 3. 各商品 9 折後收入（前 10 名） ---")
    print(rev_by_product.head(10).to_string())
    print(f"\n整體原始總收入：${df['Original_Revenue'].sum():,.2f}")
    print(f"整體 9 折後總收入：${df['Discounted_Revenue_90'].sum():,.2f}")
else:
    print("\n[提示] 缺少銷售量或單價欄位，無法計算 9 折後收入。")

# 匯出完整分析結果 CSV
output_path = r"C:\Users\student\Downloads\Grocery_Analysis_Result.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")
print(f"\n已將逐筆計算結果存檔至：{output_path}")