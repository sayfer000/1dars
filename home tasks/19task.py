# 19. Uch xonalik son berilgan. Uning raqamlari bir xil emasligni aniglang.

a = int(input())

chek = a % 10
chek1 = (a // 10) % 10
chek2 = (a // 100) % 10
if chek != chek1 and chek1 != chek2 and chek != chek2:
    print("raqamlari teng emas")
else:
    print("teng sonlar bor")
