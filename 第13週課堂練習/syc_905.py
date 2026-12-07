"""
題號：syc_905
題名：體溫量測
描述：
保健室登記學生體溫（可以有小數），但常常打錯。
第 1 行輸入筆數 n（n ≥ 0），接下來 n 行各一筆體溫資料。
每筆資料若不是數字（例如 abc、36,5、37.5C），
請用 float() 轉換並以 try / except ValueError 捕捉，
輸出 Invalid: 原本的內容；若是數字但不在 34.0 ~ 42.0（含）之間，
輸出 Out of range: 數值（直接 print 轉換後的浮點數，例如 33.0）；
其餘為有效體溫，37.5（含）以上算發燒。
輸出格式：處理過程中的訊息，最後輸出 Valid: v、Fever: f，以及 Average: 平均（小數 1 位）；
若沒有任何有效體溫，計算平均時會發生除以 0，請用 except ZeroDivisionError 捕捉並輸出 Average: N/A。
"""

# 解答
n = int(input())
total = 0
v = 0
fever = 0
for i in range(n):
    s = input()
    try:
        t = float(s)
    except ValueError:
        print("Invalid:", s)
    else:
        if t < 34 or t > 42:
            print("Out of range:", t)
        else:
            total += t
            v += 1
            if t >= 37.5:
                fever += 1
print("Valid:", v)
print("Fever:", fever)
try:
    print(f"Average: {total / v:.1f}")
except ZeroDivisionError:
    print("Average: N/A")
