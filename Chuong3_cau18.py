#Câu 18: Vẽ các hình dưới đây
n = int(input("Nhập chiều cao (n): "))
m = int(input("Nhập chiều rộng (m): "))

for i in range(n):
    for j in range(m):
        if i == 0 or i == n-1 or j == 0 or j == m-1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
n = int(input("Nhập kích thước (n): "))

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1 or i == j or j == n - i -1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
n = int(input("Nhập chiều cao tam giác: "))

for i in range(n):
    for j in range(i + 1):
        print('*', end='')
    print()
