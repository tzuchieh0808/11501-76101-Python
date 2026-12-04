"""
題號：syc_806
題名：使用者名稱檢查
描述：
註冊帳號時，使用者名稱需依序檢查：1. 長度必須在 4～12 之間，否則輸出 Invalid: length；2. 第 1 個字元必須是英文字母（isalpha），否則輸出 Invalid: first character；3. 每個字元都必須是英文字母、數字（isalnum）或底線 _，否則輸出 Invalid: character；全部通過輸出 Valid。只輸出第一個不符合的原因。注意：輸入前後可能有多餘空白，請先 strip()；中間的空白算不合法字元。
"""

# 解答
u = input().strip()
if len(u) < 4 or len(u) > 12:
    print("Invalid: length")
elif not u[0].isalpha():
    print("Invalid: first character")
else:
    ok = True
    for ch in u:
        if not (ch.isalnum() or ch == "_"):
            ok = False
    if ok:
        print("Valid")
    else:
        print("Invalid: character")
