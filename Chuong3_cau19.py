#Câu 19: Tính giá trị biểu thức S
import math
x = float(input("Nhập x: "))
n = int(input("Nhập n: "))
S = 0
for i in range(n + 1):
    exp = 2 * i + 1       # Lũy thừa mũ lẻ: 1, 3, 5, ..., 2n+1
    S += (x ** exp) / math.factorial(exp)
print(f"S({x}, {n}) = {S}")
