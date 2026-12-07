"""
題號：syc_901
題名：每日步數存檔
描述：
手環每天記錄步數。請把 n 天的步數寫入檔案 steps.txt（每行一筆），關閉檔案後，再重新開啟讀取檔案內容來統計。
本題練習檔案三部曲：open() → write() / 讀取 → close()，不可使用 with。
輸入格式：第 1 行為天數 n（n ≥ 1），接下來 n 行各一個整數步數（0 ≤ 步數 ≤ 20000）。
輸出格式：從檔案讀出後，每行輸出 Day i: x；接著輸出 Total: T；最後輸出 Best: Day k（步數最多的那天，同步數取較早的一天）。
"""

# 解答
n = int(input())
f = open("steps.txt", "w")
for i in range(n):
    x = int(input())
    f.write(str(x) + "\n")
f.close()

f = open("steps.txt", "r")
day = 0
total = 0
best_day = 0
best = -1
for line in f:
    day += 1
    x = int(line)
    print(f"Day {day}: {x}")
    total += x
    if x > best:
        best = x
        best_day = day
f.close()
print("Total:", total)
print(f"Best: Day {best_day}")
