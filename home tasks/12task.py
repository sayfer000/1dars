# 12. A, B va C sonlari berilgan. Ulardan ikki eng katta sonlarni yig’indisini aniqlang.

a=int(input())
b=int(input())
c=int(input())

if a>c and b>c:
    print(a+b)
elif b>a and c>a:
    print(b+c)
elif a>b and c>b:
    print(a+c)