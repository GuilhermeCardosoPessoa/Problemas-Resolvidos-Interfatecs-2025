a = int(input())
final = 0
resultado = 0
for i in range(a):
    b = int(input())
    final += b
    if final < 0:
        resultado -= final
        final = 0
print(resultado)