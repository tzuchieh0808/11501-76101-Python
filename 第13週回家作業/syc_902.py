"""
題號：syc_902
題名：每月電費存檔
描述：
家裡記錄每個月的用電度數。
請把 n 個月的度數寫入檔案 power.txt（每行一筆），關閉檔案後，再重新開啟讀取檔案內容來統計。
本題練習檔案三部曲：open() → write() / 讀取 → close()，不可使用 with。
輸入格式：第 1 行為月數 n（n ≥ 1），接下來 n 行各一個整數度數（0 ≤ 度數 ≤ 999）。
輸出格式：從檔案讀出後，每行輸出 Month i: x kWh；接著輸出 Total: T kWh；最後輸出 Lowest: Month k（用電最少的月份，同度數取較早的月份）。
"""

# 解答
n = int(input())
f = open("power.txt", "w")
for i in range(n):
    x = int(input())
    f.write(str(x) + "\n")
f.close()

f = open("power.txt", "r")
month = 0
total = 0
low_month = 0
low = 1000
for line in f:
    month += 1
    x = int(line)
    print(f"Month {month}: {x} kWh")
    total += x
    if x < low:
        low = x
        low_month = month
f.close()
print(f"Total: {total} kWh")
print(f"Lowest: Month {low_month}")
