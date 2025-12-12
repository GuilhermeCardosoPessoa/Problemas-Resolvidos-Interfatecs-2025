#ajustar resolução

a, b = input().split()
c, d = input().split()

a = int(a)
b = int(b)
c = int(c)
d = int(d)

postoAtual1 = a
postoAtual2 = c
minutos = 0
while True:
    if postoAtual1 > b + a:
        postoAtual1 = 0
    if postoAtual2 > d + c:
        postoAtual2 = 0
    if minutos > 5000:
        break
    if postoAtual1 == 0 and postoAtual2 == 0:
        print(minutos)
        break
    minutos += 1
    postoAtual1 += 1
    postoAtual2 += 1
    