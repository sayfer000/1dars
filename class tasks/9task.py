# ## 9. A, B, C qiymatlarini almashtirish

# ### 📝 Shart

# A, B va C sonlari berilgan.

# A → B, B → C, C → A ko‘rinishida almashtiring.

import os
os.system("cls")
a = input()
b = input()
c = input()

temp = a
a = c
c = b
b = temp
print(f"A: {a} B: {b} C: {c}")