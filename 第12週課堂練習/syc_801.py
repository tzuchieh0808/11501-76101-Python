"""
題號：syc_801
題名：母音計數
描述：
輸入一行英文句子（可能含大小寫、數字、標點與空白）。請用 for 迴圈逐一走訪每個字元，計算母音（a、e、i、o、u，大小寫都算）與子音（母音以外的英文字母，y 算子音）的個數；數字、標點、空白都不算。
"""

# 解答
s = input()
v = 0
c = 0
for ch in s:
    if ch.lower() in "aeiou":
        v += 1
    elif ch.isalpha():
        c += 1
print("Vowels:", v)
print("Consonants:", c)
