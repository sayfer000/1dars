# 21. Uch xonalik son berilgan. Uning raqamlari o’sish yoki kamayish tartibidami

# aniqlang.

son = int(input())

yuzlik = (son / 100) % 10
onlik = (son / 10) % 10
birlik = son % 10

if yuzlik < onlik and onlik < birlik:
    print("osish tartibida")
elif yuzlik > onlik and onlik > birlik:
    print("kamayish tartibida")
else:
    print("tartib yoq")
