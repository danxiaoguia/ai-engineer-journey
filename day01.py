# 以 # 开头的这一行叫注释，Python 会完全跳过，只写给人看
# 第一个 Python 程序：验证"编辑器 → 解释器 → 输出"这条链路

print("Hello, AI Engineer")   # print() 是内置函数，把括号里的内容输出到屏幕，相当于 C 的 printf
print(1 + 2)                  # 括号里可以直接写算式，Python 会先算完再输出结果

name = input("请输入你的名字：")  

a = int(input("请输入第一个整数："))  # input() 是内置函数，获取用户输入的内容，默认是字符串类型
b = int(input("请输入第二个整数："))  # 用 int() 把字符串转换为整数类型

print(f"{name}，你输入的两个整数之和是：{a + b}")  # f-string 是 Python 3.6+ 的新特性，可以在字符串里直接嵌入变量
print(f"两数的平均值是：{(a + b) / 2}")  # 计算平均值并输出