# week2# week2print("=== 題目一：兩數加減乘除 ===")
a = float(input("請輸入第一個數字："))
b = float(input("請輸入第二個數字："))

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")

if b != 0:
    print(f"{a} / {b} = {a / b}")
else:
    print("除數不可為 0")

`