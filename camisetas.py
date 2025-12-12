#ajustar resolução

import sys
a = int(input())

b, c = map(int, input().split())
d, e = map(int, input().split())
f, g = map(int, input().split())

valores = {c : b, e: d, g : f}
lista = [c, e, g]
lista.sort(reverse=True)
resultado = 0
while a >= valores[lista[2]]:
    if a >= valores[lista[0]]:
        resultado += lista[0]
        a -= valores[lista[0]]
        continue
    elif  a >= valores[lista[1]]:
        resultado += lista[1]
        a -= valores[lista[1]]
        continue
    elif a >= valores[lista[2]]:
        resultado += lista[2]
        a -= valores[lista[2]]
print(resultado)
sys.exit()