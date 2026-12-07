"""
題號：syc_610
題名：一週運動分鐘紀錄
描述：
輸入連續 n 天（3～14 天）每天運動的分鐘數，第一行為筆數 n，接下來 n 行每行一個整數。
請分四行輸出：
(1) 最近 3 天的分鐘數（直接 print 串列）；
(2) 第 1、3、5…天（隔天）的分鐘數（直接 print 串列）；
(3) 去掉第一天和最後一天後的分鐘數（直接 print 串列）；
(4) 最近 3 天的分鐘數總和。
"""

# 解答
n = int(input())
lst = []
for i in range(n):
    lst.append(int(input()))
print(lst[-3:])
print(lst[::2])
print(lst[1:-1])
print(sum(lst[-3:]))