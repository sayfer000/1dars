# 8. A va B sonlari berilgan (float tipida). Ularning qaysi birida qo’ldiq qismi kichik

# bo’lsa shu sonni aniqlang.

a = float(input())
b = float(input())


if a%10 < b%10:
    print(a)
else:
    print(b)