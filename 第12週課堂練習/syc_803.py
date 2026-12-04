"""
題號：syc_803
題名：日期拆解
描述：
輸入一個 8 位數的日期字串 YYYYMMDD（例如 20230105），請用分割運算子 s[start:end] 取出年、月、日。月份與日期要保留兩位數（01 不能印成 1）。最後依月份判斷季節：3～5 月 Spring、6～8 月 Summer、9～11 月 Autumn、12、1、2 月 Winter。 注意：輸入前後可能有多餘空白，請先用 strip() 去除再切片。
"""

# 解答
s = input().strip()
y = s[:4]
m = s[4:6]
d = s[6:]
print("Year:", y)
print("Month:", m)
print("Day:", d)
mm = int(m)
if 3 <= mm <= 5:
    print("Season: Spring")
elif 6 <= mm <= 8:
    print("Season: Summer")
elif 9 <= mm <= 11:
    print("Season: Autumn")
else:
    print("Season: Winter")
