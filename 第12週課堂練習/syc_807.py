"""
題號：syc_807
題名：檔名分析
描述：
輸入一個檔名（不以 . 開頭），以最後一個 . 為界，前面是主檔名，後面是副檔名（轉小寫）。請用 rfind() 找最後一個 . 的位置；若找不到（回傳 -1），副檔名為 none。再依副檔名判斷類型：py 為 Python、jpg 或 png 為 Image、docx 或 pdf 為 Document，其他（含 none）為 Other。注意：輸入前後可能有多餘空白，請先用 strip() 去除再處理。
"""

# 解答
f = input().strip()
pos = f.rfind(".")
if pos == -1:
    name = f
    ext = "none"
else:
    name = f[:pos]
    ext = f[pos + 1:].lower()
print("Name:", name)
print("Extension:", ext)
if ext == "py":
    print("Type: Python")
elif ext == "jpg" or ext == "png":
    print("Type: Image")
elif ext == "docx" or ext == "pdf":
    print("Type: Document")
else:
    print("Type: Other")
