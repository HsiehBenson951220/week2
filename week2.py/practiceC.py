class Converter:
    # 長度：公里 <-> 英里
    def length(self, value):
        km_to_mile = value * 0.621371
        mile_to_km = value / 0.621371
        print(f"{value} 公里 = {km_to_mile:.2f} 英里")
        print(f"{value} 英里 = {mile_to_km:.2f} 公里")

    # 溫度：攝氏 <-> 華氏
    def temperature(self, value):
        c_to_f = value * 9/5 + 32
        f_to_c = (value - 32) * 5/9
        print(f"{value} °C = {c_to_f:.2f} °F")
        print(f"{value} °F = {f_to_c:.2f} °C")

    # 重量：公斤 <-> 磅
    def weight(self, value):
        kg_to_lb = value * 2.20462
        lb_to_kg = value / 2.20462
        print(f"{value} 公斤 = {kg_to_lb:.2f} 磅")
        print(f"{value} 磅 = {lb_to_kg:.2f} 公斤")


# 主程式
if __name__ == "__main__":
    converter = Converter()

    print("請選擇轉換類型：length / temperature / weight")
    choice = input("輸入類型：").strip().lower()
    value = float(input("輸入數值："))

    if choice == "length":
        converter.length(value)
    elif choice == "temperature":
        converter.temperature(value)
    elif choice == "weight":
        converter.weight(value)
    else:
        print("輸入錯誤，請輸入 length / temperature / weight")