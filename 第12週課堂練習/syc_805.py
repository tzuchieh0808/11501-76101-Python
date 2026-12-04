"""
題號：syc_805
題名：密碼強度
描述：
註冊網站時要檢查密碼強度。輸入一個密碼（不含空白），請用 isupper()、islower()、isdigit() 逐字元統計大寫字母、小寫字母、數字與其他符號的個數。長度至少 8 且大寫、小寫、數字都至少 1 個為 Strong，否則為 Weak。 注意：輸入前後可能有多餘空白，請先用 strip() 去除再處理。
"""

# 解答
pw = input().strip()
up = 0
low = 0
dig = 0
other = 0
for ch in pw:
    if ch.isupper():
        up += 1
    elif ch.islower():
        low += 1
    elif ch.isdigit():
        dig += 1
    else:
        other += 1
print("Upper:", up)
print("Lower:", low)
print("Digit:", dig)
print("Other:", other)
if len(pw) >= 8 and up > 0 and low > 0 and dig > 0:
    print("Strength: Strong")
else:
    print("Strength: Weak")
