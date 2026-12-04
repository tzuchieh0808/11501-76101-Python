"""
題號：syc_802
題名：字元碼總和
描述：
輸入一個字串，請用 for 迴圈走訪每個字元，依序輸出該字元與它的 ASCII 碼（用 ord()），最後輸出所有 ASCII 碼的總和。 注意：平台的輸入前後可能有多餘空白，請先用 strip() 去除，否則空白（ASCII 32）也會被算進去。
"""

# 解答
s = input().strip()
total = 0
for ch in s:
    print(ch, ord(ch))
    total += ord(ch)
print("Total:", total)
