# ## 11. Kunlarni soat, daqiqa, soniyaga aylantirish

# ### 📝 Shart

# Kunlar soni beriladi.

# Uni soat, daqiqa va soniyaga aylantiring.

import os
os.system("cls")

kun = input()

print(f"{kun} kun {int(kun)*24} soatga teng")
print(f"{kun} kun {((int(kun)*24)*60)} teng")
print(f"{kun} kun {(((int(kun)*24)*60)*60)} teng")
