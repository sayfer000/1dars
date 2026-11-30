# ## 10. Hisobni mehmonlarga bo‘lish

# ### 📝 Shart

# Umumiy narx va mehmonlar soni beriladi.

# Har bir kishi qancha to‘lashi kerakligini chiqaring.
import os
os.system("cls")
umumiy = input("umumiy chet: ")
son = input("mehmonlar soni: ")
print(f"Har biri kishi {(int(umumiy)/int(son))} so'mdan to'laydi")