# 單位轉換程式

# 1. 長度轉換：公里 → 英里
print("=== 長度轉換 ===")
km = float(input("請輸入公里數："))
miles = km * 0.621371
print(f"{km} 公里 = {miles} 英里")

# 2. 溫度轉換：攝氏 → 華氏
print("\n=== 溫度轉換 ===")
celsius = float(input("請輸入攝氏溫度："))
fahrenheit = celsius * 9/5 + 32
print(f"{celsius} °C = {fahrenheit} °F")

# 3. 重量轉換：公斤 → 磅
print("\n=== 重量轉換 ===")
kg = float(input("請輸入公斤數："))
pounds = kg * 2.20462
print(f"{kg} 公斤 = {pounds} 磅")