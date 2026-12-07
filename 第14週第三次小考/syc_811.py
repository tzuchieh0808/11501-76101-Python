"""
題號：syc_811
題名：母音子音與其他字元計數
描述：
輸入一行英文句子（可能含大小寫、數字、標點與空白）。
請用 for 迴圈逐一走訪每個字元，
計算母音（a、e、i、o、u，大小寫都算）、子音（母音以外的英文字母，y 算子音）與其他字元（數字、標點、空白等非英文字母）的個數，
分三行輸出：
(1) Vowels: 母音個數；
(2) Consonants: 子音個數；
(3) Others: 其他字元個數。
不可使用 count（變數名稱也不要含有 count）。
"""

# 解答
s = input()
v = 0
c = 0
o = 0
for ch in s:
    if ch.lower() in "aeiou":
        v += 1
    elif ch.isalpha():
        c += 1
    else:
        o += 1
print("Vowels:", v)
print("Consonants:", c)
print("Others:", o)
