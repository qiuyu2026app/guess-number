import random
秘密数字 = random.randint(1, 100)
猜测次数 = 0
while True:
    猜测次数 += 1
    你的猜测 = int(input("请输入你猜的数字(1-100):"))
    if 你的猜测 > 秘密数字:
        print("猜大了")
    elif 你的猜测 < 秘密数字:
        print("猜小了")
    else:
        print("恭喜你猜中了！这个数字是:" + str(秘密数字))
        print("你一共猜测了", 猜测次数, "次。")
        break