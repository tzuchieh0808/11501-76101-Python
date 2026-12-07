"""
題號：syc_903
題名：安全除法
描述：
分兩行輸入 a 與 b，計算 a / b。請只用 try / except / else / finally 處理錯誤，不可使用 if。
輸出格式：成功時輸出 a / b = 結果（結果取小數 2 位，可用 f"{a / b:.2f}"）；
b 為 0 時捕捉 ZeroDivisionError，輸出 Error: division by zero；
a 或 b 不是整數（例如 abc、3.5）時捕捉 ValueError，輸出 Error: not an integer；不論成功與否，最後一行都要在 finally 中輸出 Done。
"""

# 解答
try:
    a = int(input())
    b = int(input())
    ans = a / b
except ZeroDivisionError:
    print("Error: division by zero")
except ValueError:
    print("Error: not an integer")
else:
    print(f"{a} / {b} = {ans:.2f}")
finally:
    print("Done")
