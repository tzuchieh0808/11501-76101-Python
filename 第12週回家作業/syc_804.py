"""
題號：syc_804
題名：時間拆解
描述：
輸入一個 6 位數的 24 小時制時間字串 HHMMSS（例如 090507），請用分割運算子取出時、分、秒，三者都要保留兩位數。小時 00～11 為 AM，12～23 為 PM。 注意：輸入前後可能有多餘空白，請先用 strip() 去除再切片。
"""

# 解答
s = input().strip()
h = s[:2]
m = s[2:4]
sec = s[4:]
print("Hour:", h)
print("Minute:", m)
print("Second:", sec)
if int(h) < 12:
    print("Period: AM")
else:
    print("Period: PM")
