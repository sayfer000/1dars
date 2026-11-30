# 23. X va Y sonlari berilgan. Bu sonlar koordinata o’qining qaysi chorakgida ekanligni aniqlang.


x = int(input())
y = int(input())

if x>0 and y>0:
    print("birinchi chorak")
elif x<0 and y<0:
    print("uchinchi chorak")
elif x>0 and y<0:
    print("tortinchi chorak")
elif x<0 and y>0:
    print("ikkichi chorak")