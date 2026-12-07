"""
題號：syc_906
題名：計步器上傳
描述：
計步器把每天的步數上傳到 App，但訊號不好時資料會亂掉。
第 1 行輸入筆數 n（n ≥ 0），接下來 n 行各一筆步數資料。
每筆資料若不是整數（例如 8k、1200.5），請以 try / except ValueError 捕捉，輸出 Corrupted: 原本的內容；
若是整數但不在 0 ~ 50000 之間，輸出 Out of range: 數值；
其餘為有效步數，10000（含）以上算達標。
輸出格式：處理過程中的訊息，最後輸出 Days: v、Goal reached: g，以及 Average: 平均（整數，用 // 計算）；
若沒有任何有效步數，// 也會發生除以 0，請用 except ZeroDivisionError 捕捉並輸出 Average: N/A。
"""

# 解答
n = int(input())
total = 0
v = 0
g = 0
for i in range(n):
    s = input()
    try:
        x = int(s)
    except ValueError:
        print("Corrupted:", s)
    else:
        if x < 0 or x > 50000:
            print("Out of range:", x)
        else:
            total += x
            v += 1
            if x >= 10000:
                g += 1
print("Days:", v)
print("Goal reached:", g)
try:
    print("Average:", total // v)
except ZeroDivisionError:
    print("Average: N/A")
