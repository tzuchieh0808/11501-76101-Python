"""
題號：syc_808
題名：網址解析
描述：
輸入一個網址，格式為 協定://網域/路徑（路徑可能沒有）。請用 find() 找出 :// 的位置取得協定與網域；網域到下一個 / 為止（可用 find("/", 起始位置) 從網域開頭往後找），若沒有 / 則路徑為 /。用 startswith() 判斷是否為 https 開頭：協定是 https 時 Secure: Yes，否則 No。注意：輸入前後可能有多餘空白，請先用 strip() 去除再處理。
"""

# 解答
url = input().strip()
p = url.find("://")
proto = url[:p]
rest = p + 3
slash = url.find("/", rest)
if slash == -1:
    domain = url[rest:]
    path = "/"
else:
    domain = url[rest:slash]
    path = url[slash:]
print("Protocol:", proto)
print("Domain:", domain)
print("Path:", path)
if url.startswith("https://"):
    print("Secure: Yes")
else:
    print("Secure: No")
