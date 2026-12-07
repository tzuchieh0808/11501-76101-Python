"""
題號：syc_904
題名：平均速度
描述：
分兩行輸入距離 d（公里）與時間 t（小時），計算平均速度 d / t。
請只用 try / except / else / finally 處理錯誤，不可使用 if。
輸出格式：成功時輸出 Speed: 結果 km/h（結果取小數 2 位）；
t 為 0 時捕捉 ZeroDivisionError，輸出 Error: time cannot be zero；
d 或 t 不是整數時捕捉 ValueError，輸出 Error: please enter integers；
不論成功與否，最後一行都要在 finally 中輸出 Finished。
"""

# 解答
try:
    d = int(input())
    t = int(input())
    v = d / t
except ZeroDivisionError:
    print("Error: time cannot be zero")
except ValueError:
    print("Error: please enter integers")
else:
    print(f"Speed: {v:.2f} km/h")
finally:
    print("Finished")
